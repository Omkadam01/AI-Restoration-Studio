#!/usr/bin/env python3
"""Verify AI Restoration Studio v2.0 local model checkpoints and dataset manifests."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    models_manifest = json.loads((REPO_ROOT / "models" / "manifest.json").read_text(encoding="utf-8"))
    datasets_manifest = json.loads((REPO_ROOT / "datasets" / "manifest.json").read_text(encoding="utf-8"))

    print("=== Model Checkpoint Inventory ===")
    models_dir = REPO_ROOT / "models"
    pth_files = sorted(p for p in models_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".pth", ".pt"})
    print(f"Discovered .pth/.pt files under models/: {len(pth_files)}")
    for p in pth_files:
        print(f"  - {p.relative_to(REPO_ROOT)} ({p.stat().st_size:,} bytes)")

    rt = models_manifest.get("runtime_checkpoints_documented", {})
    missing_core = []
    for group in ("restoration", "super_resolution"):
        for rel in rt.get(group, {}).get("expected_paths", []):
            p = REPO_ROOT / rel
            if not p.exists() or p.stat().st_size < 1024:
                missing_core.append(rel)

    if missing_core:
        print("\nMissing restoration/SR runtime checkpoints:")
        for rel in missing_core:
            print(f"  - {rel}")

    print("\n=== Dataset Inventory ===")
    dd_root = REPO_ROOT / "datasets" / "defect_detection"
    if dd_root.exists():
        for cls_dir in sorted(p for p in dd_root.iterdir() if p.is_dir()):
            coco = list(cls_dir.rglob("_annotations.coco.json"))
            imgs = [p for p in cls_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}]
            print(f"  - {cls_dir.name}: {len(imgs)} images, {len(coco)} COCO annotation files")
    else:
        print("  - [MISSING] datasets/defect_detection/")

    unavail = datasets_manifest.get("unavailable_enhanced_release_archives", [])
    print(f"\nDocumented unavailable upstream dataset archives: {len(unavail)}")
    return 0 if not missing_core else 1


if __name__ == "__main__":
    raise SystemExit(main())
