#!/usr/bin/env python3
"""Static QA checks for AI Restoration Studio v2.0.

Validates:
- Python syntax & bytecode compilation across src/ and scripts/
- JSON validity of all manifests and Jupyter notebooks
- Presence of code cells in every research notebook
- Secret/credential scan across source, notebooks, docs, and configs
- Relative link integrity for Markdown files in docs/ and root README.md
"""

from __future__ import annotations

import json
import py_compile
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

SECRET_PATTERNS = [
    ("OpenAI/API key", re.compile(r"sk-[A-Za-z0-9_\-]{20,}")),
    ("GitHub PAT", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    ("HuggingFace token", re.compile(r"hf_[A-Za-z0-9]{20,}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Generic api_key assignment", re.compile(r"(?i)(api_key|secret_key|access_token|kaggle_key)\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
]


def check_python_syntax() -> list[str]:
    errors = []
    targets = list((REPO_ROOT / "src").rglob("*.py")) + list((REPO_ROOT / "scripts").rglob("*.py")) + [Path(__file__)]
    for py_file in sorted(targets):
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Syntax error in {py_file.relative_to(REPO_ROOT)}: {exc}")
    print(f"[PASS] Compiled {len(targets)} Python files." if not errors else f"[FAIL] {len(errors)} syntax errors.")
    return errors


def check_manifests() -> list[str]:
    errors = []
    for rel in ("models/manifest.json", "datasets/manifest.json"):
        p = REPO_ROOT / rel
        if not p.exists():
            errors.append(f"Missing manifest: {rel}")
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
    print("[PASS] Manifests JSON valid." if not errors else f"[FAIL] Manifest errors: {errors}")
    return errors


def check_notebooks() -> list[str]:
    errors = []
    nbs = sorted((REPO_ROOT / "research").rglob("*.ipynb"))
    for nb in nbs:
        try:
            data = json.loads(nb.read_text(encoding="utf-8"))
            cells = data.get("cells", [])
            code_cells = [c for c in cells if c.get("cell_type") == "code"]
            if not code_cells:
                errors.append(f"No code cells in {nb.relative_to(REPO_ROOT)}")
        except Exception as exc:
            errors.append(f"Invalid notebook {nb.relative_to(REPO_ROOT)}: {exc}")
    print(f"[PASS] Validated {len(nbs)} research notebooks." if not errors else f"[FAIL] {len(errors)} notebook issues.")
    return errors


def check_secrets() -> list[str]:
    errors = []
    exts = {".py", ".ipynb", ".md", ".txt", ".json", ".ps1", ".iss", ".spec", ".yml", ".yaml"}
    for fp in sorted(REPO_ROOT.rglob("*")):
        if not fp.is_file() or fp.suffix.lower() not in exts or fp.stat().st_size > 20_000_000:
            continue
        if any(skip in fp.parts for skip in (".git", ".venv", ".asset_cache", "build", "dist")):
            continue
        text = fp.read_text(encoding="utf-8", errors="ignore")
        for label, pat in SECRET_PATTERNS:
            for m in pat.finditer(text):
                snip = m.group(0)
                if any(ph in snip.lower() for ph in ("placeholder", "redacted", "your_", "example", "<api")):
                    continue
                errors.append(f"Potential secret [{label}] in {fp.relative_to(REPO_ROOT)}: {snip[:40]}...")
    print("[PASS] Secret scan clean (0 hits)." if not errors else f"[FAIL] {len(errors)} secret scan hits.")
    return errors


def check_markdown_links() -> list[str]:
    errors = []
    md_files = [REPO_ROOT / "README.md", REPO_ROOT / "CHANGELOG.md"]
    md_files += sorted((REPO_ROOT / "docs").glob("*.md"))
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
    for md in md_files:
        if not md.exists():
            continue
        text = md.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(REPO_ROOT)}: -> {target}")
    print("[PASS] Markdown relative links verified." if not errors else f"[FAIL] {len(errors)} broken links.")
    return errors


def main() -> int:
    all_errors: list[str] = []
    all_errors.extend(check_python_syntax())
    all_errors.extend(check_manifests())
    all_errors.extend(check_notebooks())
    all_errors.extend(check_secrets())
    all_errors.extend(check_markdown_links())
    if all_errors:
        print("\n=== FAILURES ===")
        for e in all_errors:
            print("  -", e)
        return 1
    print("\nALL STATIC QA CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
