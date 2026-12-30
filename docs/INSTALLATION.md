# Installation Guide

## Recommended Tested Environment

- **Operating System**: Windows 10 or Windows 11 (x64)
- **Python**: CPython **3.10.20** (64-bit)
- **Inference Device**: CPU validated; CUDA is auto-detected when a compatible GPU and PyTorch CUDA build are installed.

## Source Installation (PowerShell)

### Automated setup

```powershell
.\scripts\setup.ps1
```

### Manual setup

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Download and verify model checkpoints

```powershell
.\.venv\Scripts\python.exe scripts\download_models.py
.\.venv\Scripts\python.exe scripts\verify_assets.py
```

### Run the application

```powershell
.\.venv\Scripts\python.exe src\app.py
```

### Run the built-in self-test

```powershell
.\.venv\Scripts\python.exe src\app.py --self-test source-self-test.json
```

## Rebuilding Windows Executable and Installer

Install build dependencies in the same Python 3.10 x64 environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
```

Build the standalone executable (requires populated `models/`):

```powershell
$env:USE_TF = '0'
$env:USE_FLAX = '0'
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --distpath dist --workpath build packaging\pyinstaller\AI_Restoration_Studio_v2.spec
```

Compile the per-user Inno Setup 6 installer:

```powershell
& "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" packaging\installer\AI_Restoration_Studio_v2.iss
```

## Troubleshooting

- **`ModuleNotFoundError`**: Ensure you invoke the `.venv\Scripts\python.exe` where `requirements.txt` was installed.
- **Missing model files**: Run `scripts/verify_assets.py` to check expected paths under `models/`.
- **Camera unavailable**: Verify Windows camera permissions and ensure no other app holds the device; image upload always works without a camera.
- **PSNR/SSIM/MSE/MAE show `N/A`**: Load an aligned, same-size clean reference image inside **View Metrics**.
