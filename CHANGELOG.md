# Changelog

## [2.0.0] — Prepared Locally (Pending Release Approval)

### Added
- Consolidated PyQt6 desktop application (`src/app.py`) integrating image restoration, 2× super-resolution, four-class industrial defect detection (Blowhole, Crack, Fray, Break), embedded BRISQUE SVM scoring, SQLite session persistence, batch rollover, manual inspector decisions, and two-page PDF batch summary generation.
- 20 defect-detection research notebooks across SegFormer, DeepLabV3+, HRNet, U-Net++, U-Net, and Attention U-Net under `research/defect_detection/`.
- Four-class defect detection dataset in COCO format (`datasets/defect_detection/`).
- Machine-readable `models/manifest.json` and `datasets/manifest.json` with verified upstream SHA-256 checksums.
- Idempotent `scripts/download_models.py` (HTTPS, retry, SHA-256 verification, zip-slip-safe extraction), `scripts/verify_assets.py`, and `scripts/setup.ps1`.
- Reconstructed relative-path PyInstaller spec (`packaging/pyinstaller/AI_Restoration_Studio_v2.spec`), custom hook, and Inno Setup 6 per-user installer script (`packaging/installer/AI_Restoration_Studio_v2.iss`).
- Automated static QA suite (`tests/test_static_and_notebooks.py`).
- Updated v2.0 technical documentation under `docs/`.

### Preserved
- Original Repository A (`v1.0`) Git history on `main` (verified Git bundle backup created).
- Original v1.0 **Restormer** and **EDSR** experiments, benchmark CSVs, training histories, evaluation CLI, and historical project reports.
- Deduplicated the 6 byte-identical restoration/super-resolution notebooks across v1.0 and enhanced repositories (ESRGAN, RCAN, SRCNN, SwinIR, MPRNet, MIRNet-v2).

### Changed
- Standardized product identity to **AI Restoration Studio v2.0** across window title, PDF reports, runtime data directories (`%LOCALAPPDATA%\AIRestorationStudio`), installer metadata, and documentation.
- Reorganized repository into clean, flat top-level structure separating `src/`, `models/`, `research/`, `datasets/`, `benchmarks/`, `scripts/`, `packaging/`, `tests/`, `docs/`, and `assets/`.
- Normalized inconsistent filenames and removed `Copy of` prefixes.
- Updated `src/app.py` path resolution so it runs directly from `src/app.py` with sibling repo-root `models/` and `outputs/` directories as well as inside a PyInstaller bundle.

## [1.0.0] — Original Release

- Initial AI Restoration Studio desktop application, evaluation CLI, and 9 restoration/super-resolution model experiments (Restormer, MIRNet-v2, MPRNet, NAFNet, EDSR, ESRGAN, RCAN, SRCNN, SwinIR).
