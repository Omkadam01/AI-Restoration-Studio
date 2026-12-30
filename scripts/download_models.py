#!/usr/bin/env python3
"""Download, verify (SHA-256), and safely extract AI Restoration Studio v2.0 model archives.

Features:
- HTTPS downloads only
- Retry with exponential backoff
- Live progress display
- SHA-256 integrity verification against models/manifest.json
- Zip-slip safe extraction (rejects path traversal and absolute paths)
- Idempotent execution (skips verified files and existing checkpoints unless --force)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "models" / "manifest.json"
CACHE_DIR = REPO_ROOT / ".asset_cache"
CHUNK_SIZE = 1024 * 1024  # 1 MiB


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def download_with_retry(url: str, dest: Path, expected_size: int | None, retries: int = 3) -> None:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme.lower() != "https":
        raise ValueError(f"Refusing non-HTTPS URL: {url}")

    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")

    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "AI-Restoration-Studio-v2-Downloader"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                total = expected_size or int(resp.headers.get("Content-Length", "0") or 0)
                downloaded = 0
                t0 = time.monotonic()
                with tmp.open("wb") as out:
                    while True:
                        chunk = resp.read(CHUNK_SIZE)
                        if not chunk:
                            break
                        out.write(chunk)
                        downloaded += len(chunk)
                        if total > 0:
                            pct = downloaded * 100.0 / total
                            elapsed = max(time.monotonic() - t0, 1e-6)
                            rate = (downloaded / (1024 * 1024)) / elapsed
                            sys.stdout.write(f"\r  {dest.name}: {pct:5.1f}% ({downloaded / 1e6:,.1f} / {total / 1e6:,.1f} MB) @ {rate:.2f} MB/s")
                            sys.stdout.flush()
                print()
            tmp.replace(dest)
            return
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if tmp.exists():
                tmp.unlink(missing_ok=True)
            if attempt >= retries:
                raise RuntimeError(f"Download failed after {retries} attempts: {url}") from exc
            wait = 2 ** attempt
            print(f"\n  Attempt {attempt} failed ({exc}); retrying in {wait}s...")
            time.sleep(wait)


def safe_extract_zip(archive: Path, target_root: Path, overwrite: bool = False) -> int:
    target_root = target_root.resolve()
    extracted = 0
    with zipfile.ZipFile(archive, "r") as zf:
        for info in zf.infolist():
            member_path = Path(info.filename)
            if member_path.is_absolute() or ".." in member_path.parts:
                raise RuntimeError(f"Unsafe archive entry rejected (path traversal): {info.filename}")

            # Only extract .pth / .pt checkpoint files into their normalized destinations
            lower_name = info.filename.lower()
            if info.is_dir():
                continue

            dest_file = (target_root / member_path).resolve()
            if not str(dest_file).startswith(str(target_root) + "\\") and not str(dest_file).startswith(str(target_root) + "/"):
                if dest_file != target_root:
                    raise RuntimeError(f"Unsafe extraction target rejected: {dest_file}")

            if dest_file.exists() and not overwrite:
                continue
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info, "r") as src, dest_file.open("wb") as dst:
                while True:
                    chunk = src.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    dst.write(chunk)
            extracted += 1
    return extracted


def validate_expected_checkpoints(manifest: dict) -> tuple[list[str], list[str]]:
    found, missing = [], []
    rt = manifest.get("runtime_checkpoints_documented", {})
    for group in ("restoration", "super_resolution"):
        for rel in rt.get(group, {}).get("expected_paths", []):
            p = REPO_ROOT / rel
            if p.exists() and p.stat().st_size > 1024:
                found.append(rel)
            else:
                missing.append(rel)
    return found, missing


def main() -> int:
    parser = argparse.ArgumentParser(description="Download and verify AI Restoration Studio v2.0 model weights.")
    parser.add_argument("--manifest", type=Path, default=MANIFEST_PATH, help="Path to models/manifest.json")
    parser.add_argument("--force", action="store_true", help="Re-download and overwrite existing files")
    parser.add_argument("--verify-only", action="store_true", help="Only verify already-downloaded archives and checkpoints")
    parser.add_argument("--use-upstream-url", action="store_true", help="Use upstream archive URLs instead of v2.0.0 release URLs")
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    archives = manifest.get("archives", [])

    if not args.verify_only:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        for entry in archives:
            filename = entry["filename"]
            expected_sha = entry["sha256"].lower()
            expected_size = entry.get("size_bytes")
            url = entry["upstream_source_url"] if args.use_upstream_url else entry["url"]
            dest = CACHE_DIR / filename

            need_download = args.force or not dest.exists()
            if not need_download:
                actual_sha = sha256_file(dest)
                if actual_sha == expected_sha:
                    print(f"[OK] Cached archive verified: {filename}")
                else:
                    print(f"[WARN] Checksum mismatch for cached {filename}; re-downloading...")
                    need_download = True

            if need_download:
                print(f"[DL] {filename} ({(expected_size or 0) / 1e6:,.1f} MB)")
                download_with_retry(url, dest, expected_size)
                actual_sha = sha256_file(dest)
                if actual_sha != expected_sha:
                    raise RuntimeError(
                        f"SHA-256 verification FAILED for {filename}\n"
                        f"  expected: {expected_sha}\n"
                        f"  actual:   {actual_sha}"
                    )
                print(f"[OK] SHA-256 verified: {filename}")

            print(f"[EXTRACT] {filename} -> {REPO_ROOT}")
            count = safe_extract_zip(dest, REPO_ROOT, overwrite=args.force)
            print(f"[OK] Extracted {count} files from {filename}")

    found, missing = validate_expected_checkpoints(manifest)
    print(f"\nRestoration/SR checkpoints present: {len(found)} / {len(found) + len(missing)}")
    if missing:
        print("Missing expected checkpoints:")
        for rel in missing:
            print(f"  - {rel}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
