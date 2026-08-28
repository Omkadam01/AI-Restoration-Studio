# Application Source Code

[← App guide](../README.md) · [Main README](../../README.md)

This directory contains the PyQt6 implementation of **AI Restoration Studio**.

| Path | Purpose |
|---|---|
| `app.py` | Desktop entrypoint, model definitions/loading, tiled inference, interface, and save workflow |
| `assets/ai_restoration_studio_logo.png` | Application branding image |
| `assets/ai_restoration_studio_logo.ico` | Windows executable and installer icon |

Run from the repository root:

```powershell
python "App\Source Codepp.py"
```

The source expects final Restormer and EDSR checkpoints under `Models/Final_Selected_Models/`. Do not relocate checkpoints without updating and testing the corresponding resource-resolution logic.
