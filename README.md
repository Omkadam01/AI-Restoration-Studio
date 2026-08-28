# AI Restoration Studio

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Research%20Pipeline-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Windows](https://img.shields.io/badge/Windows-Desktop%20Application-0078D4?logo=windows&logoColor=white)](#windows-application)
[![GitHub](https://img.shields.io/badge/GitHub-Publication%20Ready-181717?logo=github)](#repository-notes)
[![Research Project](https://img.shields.io/badge/Research-Image%20Restoration-1F6FEB)](#citation)

**AI Restoration Studio** is a research and engineering platform for restoring degraded grayscale microscopy and semiconductor images. It combines a same-resolution restoration stage with 2× super-resolution, and provides trained checkpoints, reproducible notebooks, reference-based evaluation, benchmark artifacts, and a Windows desktop interface.

> **Release policy:** the raw dataset ZIP and standalone Windows EXE are distributed externally. They must not be committed to the public GitHub repository.

## Project highlights

- Fixed, reproducible **Restormer → EDSR ×2** deployment pipeline.
- PyQt6 desktop application for image selection, restoration, comparison, and saving.
- Command-line inference for denoising, super-resolution, and full-pipeline execution.
- Nine retained model experiments spanning CNN, attention, GAN, and transformer families.
- Model checkpoints, notebooks, benchmark histories, metrics, and qualitative comparisons.
- Dataset audit, 34-page technical report, and project presentation.
- Tiled inference designed to control memory use on large microscopy images.

## Problem statement

Microscopy and semiconductor imagery may contain acquisition noise, contrast degradation, optical distortion, and insufficient spatial resolution. These defects can obscure fine edges and structural detail needed for visual inspection and downstream analysis. AI Restoration Studio provides a controlled two-stage workflow that first restores an image at its original resolution and then produces a 2× reconstruction.

The project is a research tool. Restored detail must be interpreted carefully because learned models can suppress real features or introduce plausible-looking artifacts.

## Features

- Still-image restoration through a graphical Windows application.
- Restormer-based same-resolution denoising and restoration.
- EDSR-based 2× super-resolution.
- Side-by-side input, restored, and super-resolved previews.
- CPU execution and automatic CUDA use when a compatible PyTorch build is available.
- Reproducible CLI modes: `denoise`, `sr`, and `full`.
- Optional PSNR, SSIM, MAE, MSE, and RMSE calculation when matching ground truth is supplied.
- Per-image metrics, summary JSON, restored PNG outputs, training curves, and visual comparisons.

## Dataset

The **AI Restoration Studio Dual Restoration Dataset** supports two paired learning tasks:

1. **Same-resolution restoration:** degraded 1024×768 input → clean 1024×768 target.
2. **2× super-resolution:** 512×384 low-resolution input → 1024×768 high-resolution target.

The retained dataset documentation records 4,158 paired source images with a shared source-level split of 2,910 training, 831 validation, and 417 test samples. Legacy archive identifiers are documented only where needed for reproducibility.

### Dataset download

**Google Drive:** [https://drive.google.com/file/d/1l88Kwbt7NwBfuKtLiazW4QC5Yq59tPTm/view?usp=sharing](https://drive.google.com/file/d/1l88Kwbt7NwBfuKtLiazW4QC5Yq59tPTm/view?usp=sharing)

> Due to GitHub storage limitations, the complete dataset is distributed externally. Download the full dataset using the Google Drive link above. Do not commit the approximately 7 GB dataset ZIP.

See the [Dataset guide](Dataset/README.md) and [dataset audit documentation](Dataset/Report/README.md).

## Restoration pipeline

```mermaid
flowchart LR
    A[Degraded input image] --> B[Load and normalize]
    B --> C[Restormer restoration]
    C --> D[Restored image at native resolution]
    D --> E[EDSR 2× super-resolution]
    E --> F[Enhanced output]
    F --> G[Preview, save, or evaluate]
```

The desktop application and evaluation utility use the final checkpoints in `Models/Final_Selected_Models/`. Tiled prediction with overlap reduces boundary artifacts and controls memory consumption.

## Models used

| Model | Task | Repository role |
|---|---|---|
| Restormer | Same-resolution restoration | Final selected restoration stage |
| EDSR | 2× super-resolution | Final selected super-resolution stage |
| MIRNet-v2 | Restoration | Multi-scale benchmark |
| MPRNet | Restoration | Multi-stage benchmark |
| NAFNet | Restoration | Efficient restoration benchmark |
| SRCNN | Super-resolution | Lightweight CNN baseline |
| RCAN | Super-resolution | Channel-attention benchmark |
| ESRGAN | Super-resolution | Perceptual/GAN benchmark |
| SwinIR | Super-resolution | Transformer benchmark |

Checkpoint details and Git LFS guidance are provided in [Models/README.md](Models/README.md).

## Desktop application

The PyQt6 application loads the final Restormer and EDSR checkpoints, accepts an input image, performs the two restoration stages, displays the results, and allows the processed output to be saved.

### Windows application

**EXE download:** [https://drive.google.com/file/d/1CiFsCKxAI3z7dHr7MzV6Pxut9kp8Anh7/view?usp=sharing](https://drive.google.com/file/d/1CiFsCKxAI3z7dHr7MzV6Pxut9kp8Anh7/view?usp=sharing)

> The standalone Windows application is distributed separately because of its size. Download the latest executable using the Google Drive link above.

Detailed setup and usage instructions are available in [App/README.md](App/README.md).

## Installation from source

Python 3.10 or newer is recommended.

```powershell
git clone <repository-url>
cd AI-Restoration-Studio
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python "App\Source Codepp.py"
```

For GPU acceleration, install the PyTorch build appropriate for the local CUDA environment before installing the remaining requirements.

## How to reproduce results

1. Download and extract the dataset outside the repository.
2. Preserve the documented source-level train/validation/test split.
3. Install the dependencies and ensure Git LFS checkpoints are available.
4. Run the final pipeline:

```powershell
python Evaluation\inference.py --input sample.png --mode full --output-dir inference_outputs
```

Run an individual stage:

```powershell
python Evaluation\inference.py --input noisy_images --mode denoise
python Evaluation\inference.py --input low_resolution_images --mode sr
```

Calculate reference metrics only when aligned ground truth is available:

```powershell
python Evaluation\inference.py --input test_inputs --ground-truth test_targets --mode full
```

See [Evaluation/README.md](Evaluation/README.md) for input matching and interpretation guidance.

## Repository structure

```text
AI-Restoration-Studio/
├── README.md
├── requirements.txt
├── App/
│   ├── README.md
│   ├── EXE/                    # Local/external standalone build; exclude from public Git
│   ├── Installer/              # Compiled Windows installer
│   ├── ISS/                    # Inno Setup definition
│   └── Source Code/            # PyQt6 application and assets
├── Models/
│   ├── README.md
│   ├── Final_Selected_Models/  # Deployed Restormer and EDSR
│   ├── Restoration_Models/     # MIRNet-v2, MPRNet, NAFNet
│   └── Super_Resolution_Models/# SRCNN, EDSR, RCAN, ESRGAN, SwinIR
├── Evaluation/                 # Reproducible inference and reference metrics
├── Dataset/                    # Metadata and audit; raw ZIP excluded from GitHub
├── Outputs/                    # Benchmarks, plots, examples, and demonstration video
└── Documentation/
    ├── Comprehensive_Document/ # Technical report
    └── PPT/                    # Presentation
```

## Results and outputs

The repository retains model-specific histories, aggregate result tables, per-image metrics, training curves, prediction grids, and labelled test comparisons. Metrics from independently authored notebooks should be compared only after confirming equivalent preprocessing, crop, border, and metric settings.

### Example comparisons

**Restormer restoration**

![Restormer test comparison](Outputs/Output_Imgs/Test_Outputs/Restormer_test_comparison.png)

**EDSR 2× super-resolution**

![EDSR test comparison](Outputs/Output_Imgs/Test_Outputs/EDSR_test_comparison.png)

Browse the full [Outputs guide](Outputs/README.md).

## Documentation

- [Documentation index](Documentation/README.md)
- [Comprehensive project report](Documentation/Comprehensive_Document/Final_Project_Report.pdf)
- [Project presentation](Documentation/PPT/AI_Restoration_Studio_Project_Presentation.pptx)
- [Dataset audit report](Dataset/Report/Dataset_Audit_Report.pdf)

## Repository notes

- Large model files are tracked using **Git LFS**.
- The raw dataset ZIP is intentionally excluded from the public repository.
- The standalone EXE is distributed through Google Drive.
- The repository contains source code, documentation, screenshots, benchmarks, reports, notebooks, and reproducibility resources.
- Empty local folders are not guaranteed to appear in Git because Git tracks files, not directories.

## Future scope

- Harmonize all model evaluations under one immutable test protocol.
- Add memory, latency, and throughput benchmarks across CPU and GPU targets.
- Evaluate domain shift across microscopy devices, materials, and acquisition conditions.
- Add uncertainty and failure-case reporting for restored features.
- Provide signed Windows releases and automated integrity checks.
- Add continuous integration for source syntax, inference smoke tests, and documentation links.

## Citation

If this repository supports your work, cite the software and the exact release or commit used:

```bibtex
@software{ai_restoration_studio_2026,
  title  = {AI Restoration Studio},
  author = {AI Restoration Studio Contributors},
  year   = {2026},
  note   = {Image restoration and 2x super-resolution research software}
}
```

Also cite the original publications for any model architecture used in derived research.

## License

A project-level `LICENSE` file is not currently included. Until an explicit license is added, the repository should not be interpreted as granting permission to copy, modify, or redistribute its contents. Before public release, select a license compatible with the dataset terms, model implementations, checkpoints, and third-party dependencies.

## Acknowledgements

This project builds on the PyTorch, PyQt6, OpenCV, Pillow, NumPy, and scikit-image ecosystems and on the research communities behind Restormer, EDSR, MIRNet-v2, MPRNet, NAFNet, SRCNN, RCAN, ESRGAN, and SwinIR. Source imagery provenance documented by the project includes NFFA-Europe resources; users must follow the authoritative source-data terms.
