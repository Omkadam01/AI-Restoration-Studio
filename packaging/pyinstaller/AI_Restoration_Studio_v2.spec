# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller specification for AI Restoration Studio v2.0 (Windows x64).

Reconstructed with relative repository paths (no developer-machine absolute paths).
Build from repository root:
    $env:USE_TF = '0'
    $env:USE_FLAX = '0'
    python -m PyInstaller --noconfirm --distpath dist --workpath build packaging/pyinstaller/AI_Restoration_Studio_v2.spec
"""

from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

REPO_ROOT = Path(SPECPATH).resolve().parents[1]
SRC_APP = REPO_ROOT / "src" / "app.py"
MODELS_DIR = REPO_ROOT / "models"
ICON_PATH = REPO_ROOT / "src" / "assets" / "ai_restoration_studio_logo.ico"

datas = []
if MODELS_DIR.exists():
    for fp in sorted(MODELS_DIR.rglob("*")):
        if fp.is_file() and fp.suffix.lower() in {".pth", ".pt"}:
            rel_parent = fp.relative_to(REPO_ROOT).parent
            datas.append((str(fp), str(rel_parent)))

datas += collect_data_files("reportlab")
datas += collect_data_files("skimage")

hiddenimports = [
    "cv2",
    "PIL",
    "PIL.Image",
    "scipy",
    "scipy.ndimage",
    "skimage",
    "skimage.metrics",
    "segmentation_models_pytorch",
    "transformers",
    "transformers.models.segformer",
    "timm",
    "reportlab",
    "pypdf",
]
hiddenimports += collect_submodules("segmentation_models_pytorch")

a = Analysis(
    [str(SRC_APP)],
    pathex=[str(REPO_ROOT / "src")],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[str(REPO_ROOT / "packaging" / "pyinstaller" / "packaging_hooks")],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["tensorflow", "tensorboard", "flax", "jax", "jupyter", "notebook"],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="AI-Restoration-Studio-v2.0.0-Windows",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(ICON_PATH) if ICON_PATH.exists() else None,
)
