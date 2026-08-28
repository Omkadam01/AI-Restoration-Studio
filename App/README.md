# AI Restoration Studio Desktop Application

[← Back to the main README](../README.md)

The desktop application provides a PyQt6 interface for the final **Restormer → EDSR ×2** restoration workflow.

## Application workflow

```mermaid
flowchart LR
    A[Select microscopy image] --> B[Validate and normalize]
    B --> C[Restormer restoration]
    C --> D[EDSR 2× super-resolution]
    D --> E[Compare previews]
    E --> F[Save processed output]
```

The application resolves the deployed checkpoints from [`Models/Final_Selected_Models/`](../Models/Final_Selected_Models/) and uses tiled inference to manage memory on larger inputs.

## Windows application download

**EXE:** [https://drive.google.com/file/d/1CiFsCKxAI3z7dHr7MzV6Pxut9kp8Anh7/view?usp=sharing](https://drive.google.com/file/d/1CiFsCKxAI3z7dHr7MzV6Pxut9kp8Anh7/view?usp=sharing)

> The standalone Windows application is distributed separately because of its size. Download the latest executable using the Google Drive link above. The standalone EXE must not be committed to the public GitHub repository.

## Run from source

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python "App\Source Codepp.py"
```

The final checkpoints must remain in:

```text
Models/Final_Selected_Models/Restormer/Restormer_weights.pth
Models/Final_Selected_Models/EDSR/EDSR_weights.pth
```

## Using the application

1. Launch the application from source or the externally distributed Windows build.
2. Select a supported input image.
3. Start processing and wait for both model stages to complete.
4. Compare the original, restored, and 2× super-resolved views.
5. Save the selected output to a user-controlled location.

## App directory

```text
App/
├── README.md
├── EXE/          # Local standalone build; externally distributed
├── Installer/    # Compiled Windows setup package
├── ISS/          # Inno Setup source definition
└── Source Code/
    ├── app.py
    └── assets/
```

## Installation package

The `.iss` definition in [`ISS/`](ISS/) packages the standalone executable into a Windows installer. Rebuild the EXE before compiling a new installer whenever source code, assets, dependencies, or checkpoints change. The supplied binaries are unsigned; Windows may show an unknown-publisher warning.

## Troubleshooting

- **Checkpoint not found:** verify both final checkpoint paths shown above.
- **CUDA unavailable:** use CPU mode or install the correct PyTorch CUDA build for the system.
- **Out of memory:** close other GPU workloads and use smaller inputs where practical.
- **Windows warning:** verify the file source and checksum before running an unsigned build.

## Responsible use

Model output can remove real structures or introduce synthetic detail. Review restored images alongside the original and do not treat enhancement as ground-truth measurement.
