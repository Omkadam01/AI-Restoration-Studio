# AI Restoration Studio v2.0

**AI-Powered Industrial Defect Detection, Image Restoration and Super-Resolution**

A standalone Windows desktop application (PyQt6 + PyTorch) for industrial visual inspection that integrates image restoration, 2× super-resolution, four-class defect segmentation, quality metric estimation, manual inspector decisions, SQLite-backed batch tracking, and automated two-page PDF batch summary reporting.

---

## Industrial Problem Statement

Automated and semi-automated optical inspection on assembly lines frequently encounters degraded imagery caused by motion blur, sensor noise, low illumination, and insufficient spatial resolution. Running defect segmentation directly on degraded frames can miss fine surface flaws such as hairline cracks, blowholes, frays, and edge breaks. AI Restoration Studio v2.0 provides a single reproducible workstation workflow that restores degraded imagery, applies optional 2× super-resolution, runs multi-architecture defect segmentation with interactive filtering, and produces auditable batch summary reports.

## Main Functionality

- **Image Restoration**: MIRNet-v2, MPRNet, and NAFNet with automatic model selection, manual selection, or stage bypass.
- **2× Super-Resolution**: ESRGAN, RCAN, SRCNN, and SwinIR with automatic model selection, manual selection, or stage bypass.
- **Industrial Defect Detection**: SegFormer, DeepLabV3+, custom HRNet, and U-Net++ across four defect classes (**Blowhole**, **Crack**, **Fray**, **Break**).
- **Interactive Desktop UI**: Image upload, camera capture, synchronized 4-panel views (original, restored, super-resolved, combined defect overlay), zoom/pan, defect legend filtering, and model refresh.
- **Quality Metrics & References**: PSNR, SSIM, MSE, MAE (with aligned clean reference), BRISQUE (embedded SVM, no `opencv-contrib-python` required), sharpness, entropy, contrast, and per-stage latency.
- **Batch Management & Reporting**: Worker ID, batch number, product ID, sample capacity enforcement, re-inspection without duplicate counting, automatic batch rollover, manual inspector decisions (**Accepted**, **Rejected**, **Needs Review**), SQLite persistence, and automated two-page PDF batch summary reports.
- **Hardware & Self-Test**: CPU inference with automatic CUDA detection when available, plus built-in `--self-test` smoke verification.

## Application Screenshots

| Inspection Workspace | Processing & Results |
| --- | --- |
| ![AI Restoration Studio Screenshot 1](assets/screenshots/app_screenshot_01.png) | ![AI Restoration Studio Screenshot 2](assets/screenshots/app_screenshot_02.png) |
| ![AI Restoration Studio Screenshot 3](assets/screenshots/app_screenshot_03.png) | ![AI Restoration Studio Screenshot 4](assets/screenshots/app_screenshot_04.png) |

> Note: Screenshots shown above were captured from the consolidated desktop interface prior to final v2.0 window-title rebranding.

## System Architecture

```mermaid
flowchart LR
    A["Input Image / Camera Capture"] --> B["Restoration Stage (Optional)<br/>MIRNet-v2 | MPRNet | NAFNet"]
    B --> C["2x Super-Resolution (Optional)<br/>ESRGAN | RCAN | SRCNN | SwinIR"]
    C --> D["Defect Detection (Multi-Class)<br/>SegFormer | DeepLabV3+ | HRNet | U-Net++"]
    D --> E["Interactive UI Overlay & Filters<br/>Blowhole | Crack | Fray | Break"]
    E --> F["Manual Decision & SQLite Storage<br/>Accepted | Rejected | Needs Review"]
    F --> G["Two-Page PDF Batch Summary"]
```

For full component details, automatic model-selection rules, and storage layout, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Model Catalog

- **Runtime application checkpoints (22 documented)**: 3 restoration, 4 super-resolution, and 15 defect-detection checkpoints (U-Net++ Blowhole checkpoint is not present in the runtime collection).
- **Research notebooks preserved (29 unique experiment files across v1.0 and v2.0)**:
  - **Restoration**: Restormer (v1.0), MIRNet-v2, MPRNet, NAFNet.
  - **Super-Resolution**: EDSR (v1.0), ESRGAN, RCAN, SRCNN, SwinIR.
  - **Defect Detection**: SegFormer, DeepLabV3+, HRNet, U-Net++, plus separate research-only **U-Net** and **Attention U-Net** notebooks.

U-Net and Attention U-Net are research notebooks and are **not** deployed runtime models. Restormer and EDSR remain preserved from v1.0 for historical reproducibility. See [docs/MODEL_CATALOG.md](docs/MODEL_CATALOG.md) for the complete table.

## Industrial Inspection Workflow

1. Enter **Worker ID**, **Batch Number**, **Product ID**, and a positive **Samples in Batch** capacity.
2. Choose automatic selection, a specific model, or skip for restoration and super-resolution.
3. Select defect classes and choose automatic selection or a single detection architecture family.
4. Upload an image or capture from a connected camera, then click **Run Inspection**.
5. Inspect all four panels with zoom, pan, and legend filters.
6. Record a **manual** decision (**Accepted**, **Rejected**, or **Needs Review**). Decisions are never auto-assigned by model scores.
7. Export the two-page batch summary via **Save Report** or wait for automatic export upon batch rollover.

## Installation from Source

Tested target environment: **Python 3.10.20, 64-bit, Windows**.

```powershell
# Automated setup (creates .venv and installs pinned runtime dependencies)
.\scripts\setup.ps1

# Download and verify model checkpoints into models/
.\.venv\Scripts\python.exe scripts\download_models.py
.\.venv\Scripts\python.exe scripts\verify_assets.py

# Launch desktop application
.\.venv\Scripts\python.exe src\app.py

# Run built-in smoke self-test (offscreen Qt)
.\.venv\Scripts\python.exe src\app.py --self-test source-self-test.json
```

See [docs/INSTALLATION.md](docs/INSTALLATION.md) for manual steps, CUDA notes, and troubleshooting.

## Windows Application and Installer Downloads

Large binaries and model checkpoint archives are distributed via GitHub Releases rather than committed to ordinary Git history. See [docs/DOWNLOADS.md](docs/DOWNLOADS.md) and [models/manifest.json](models/manifest.json) for byte sizes, SHA-256 checksums, and current release status.

## Dataset Availability

- **Included in Git**: Four-class industrial defect detection dataset (`Blowhole`, `Crack`, `Fray`, `Break`) in COCO format under `datasets/defect_detection/`.
- **Original v1.0 restoration dataset (external)**: [SEMICON v2 Dual Dataset on Kaggle](https://www.kaggle.com/datasets/omkadam05/semicon-v2-dual-dataset).
- **Unavailable upstream archives**: Seven restoration/super-resolution ZIP archives referenced in upstream documentation were not present in the inspected release or local backups.

See [docs/DATASETS.md](docs/DATASETS.md) and [datasets/manifest.json](datasets/manifest.json) for full details.

## Research and Benchmark Results

Historical v1.0 results (9 restoration/SR models, including Restormer and EDSR) and v2.0 application model CSVs are preserved separately under `benchmarks/`. Because evaluation schemas and splits differ across notebooks (for example, `ESRGAN`/`RCAN` report LPIPS and `ms_per_image`, whereas `MIRNet_v2`/`MPRNet`/`NAFNet`/`SRCNN` report NIQE/BRISQUE/PIQE/FSIM), results are **not** presented as directly interchangeable. See [docs/RESULTS.md](docs/RESULTS.md) for recorded metrics and methodological caveats.

## Repository Structure

```text
AI-Restoration-Studio/
├── README.md
├── CHANGELOG.md
├── requirements.txt
├── requirements-build.txt
├── .gitignore
├── .gitattributes
├── src/
│   ├── app.py                     # Consolidated desktop application (v2.0)
│   └── assets/                    # Application icons and branding assets
├── models/
│   ├── README.md
│   └── manifest.json              # Release archives, checksums, expected layout
├── research/
│   ├── restoration/               # Restormer, MIRNet-v2, MPRNet, NAFNet notebooks
│   ├── super_resolution/          # EDSR, ESRGAN, RCAN, SRCNN, SwinIR notebooks
│   ├── defect_detection/          # SegFormer, DeepLabV3+, HRNet, U-Net++, U-Net, Attention U-Net
│   └── evaluation/                # Preserved v1.0 evaluation CLI utilities
├── datasets/
│   ├── README.md
│   ├── manifest.json
│   └── defect_detection/          # 4-class COCO dataset (train/valid/test)
├── benchmarks/
│   ├── restoration/               # CSV metrics, training histories, plots
│   ├── super_resolution/          # CSV metrics, training histories, plots
│   └── defect_detection/
├── scripts/
│   ├── download_models.py         # HTTPS, retry, SHA-256, zip-slip-safe extractor
│   ├── verify_assets.py           # Local checkpoint & dataset verifier
│   └── setup.ps1                  # Windows venv setup script
├── packaging/
│   ├── pyinstaller/               # Spec file and custom hooks (relative paths)
│   └── installer/                 # Inno Setup 6 script (per-user install)
├── tests/
│   └── test_static_and_notebooks.py
├── docs/
│   ├── ARCHITECTURE.md
│   ├── USER_GUIDE.md
│   ├── INSTALLATION.md
│   ├── MODEL_CATALOG.md
│   ├── DATASETS.md
│   ├── RESULTS.md
│   ├── DOWNLOADS.md
│   └── archive/                   # Preserved historical v1.0 & upstream docs
└── assets/
    └── screenshots/
```

## Limitations

- Automatic model selection uses **SSIM** (when an aligned clean reference is provided) or **BRISQUE** (no-reference perceptual estimate) for restoration/SR, and **area-weighted detected-region confidence** for defect detection. These are heuristic rankings, **not** calibrated accuracy guarantees against ground truth.
- Manual inspection decisions (**Accepted**, **Rejected**, **Needs Review**) are human inputs and are not inferred automatically.
- This is an interactive workstation inspection tool; no PLC trigger, conveyor integration, or guaranteed line-rate throughput is provided.
- Rebuilding the standalone Windows EXE/installer requires a Python 3.10 x64 Windows environment with the downloaded model checkpoints and Inno Setup 6.

## Technical Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Installation Guide](docs/INSTALLATION.md)
- [User Guide](docs/USER_GUIDE.md)
- [Model Catalog](docs/MODEL_CATALOG.md)
- [Datasets & Availability](docs/DATASETS.md)
- [Benchmark Results](docs/RESULTS.md)
- [Downloads & Checksums](docs/DOWNLOADS.md)

## Version History

- **v2.0.0** — Consolidated desktop industrial inspection platform integrating image restoration, 2× super-resolution, four-class defect detection, SQLite batch persistence, two-page PDF reporting, verified asset manifests, reproducible packaging configurations, and preserved v1.0 research history.
- **v1.0.0** — Original AI Restoration Studio featuring 9 image restoration and super-resolution experiments, the Restormer → EDSR ×2 pipeline, evaluation CLI, and initial PyQt6 application.
