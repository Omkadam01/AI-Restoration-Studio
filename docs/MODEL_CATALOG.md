# Model Catalog

This catalog tracks both **runtime application models** and **research-only experiments** across AI Restoration Studio v1.0 and v2.0.

## Restoration Models

| Model | Task | Architecture Family | Research Notebook | Runtime Integrated (v2.0) | Notes |
| --- | --- | --- | --- | --- | --- |
| MIRNet-v2 | Image Restoration | Multi-Scale Residual | `research/restoration/MIRNet_v2/MIRNet_v2.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| MPRNet | Image Restoration | Multi-Stage Progressive | `research/restoration/MPRNet/MPRNet.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| NAFNet | Image Restoration | Nonlinear Activation Free | `research/restoration/NAFNet/NAFNet.ipynb` | Yes (checkpoint in release archive) | Notebook differs by 97 bytes between v1.0 and v2.0 (see migration audit) |
| Restormer | Image Restoration | Efficient Transformer | `research/restoration/Restormer/Restormer.ipynb` | Historical v1.0 only | Preserved from v1.0; checkpoint pointer preserved in Git LFS history |

## Super-Resolution Models (2×)

| Model | Task | Architecture Family | Research Notebook | Runtime Integrated (v2.0) | Notes |
| --- | --- | --- | --- | --- | --- |
| ESRGAN | 2× Super-Resolution | GAN-based RRDB | `research/super_resolution/ESRGAN/ESRGAN.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| RCAN | 2× Super-Resolution | Residual Channel Attention | `research/super_resolution/RCAN/RCAN.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| SRCNN | 2× Super-Resolution | Classic CNN | `research/super_resolution/SRCNN/SRCNN.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| SwinIR | 2× Super-Resolution | Swin Transformer | `research/super_resolution/SwinIR/SwinIR.ipynb` | Yes (checkpoint in release archive) | Identical notebook hash across v1.0 and v2.0 |
| EDSR | 2× Super-Resolution | Enhanced Deep Residual | `research/super_resolution/EDSR/EDSR.ipynb` | Historical v1.0 only | Preserved from v1.0; checkpoint pointer preserved in Git LFS history |

## Defect Detection Models (4 Classes: Blowhole, Crack, Fray, Break)

| Architecture Family | Research Notebooks | Runtime Integrated (v2.0) | Documented Checkpoints |
| --- | --- | --- | --- |
| SegFormer (B0) | `research/defect_detection/segformer/` (4 notebooks) | Yes | 4 (Blowhole, Crack, Fray, Break) |
| DeepLabV3+ | `research/defect_detection/deeplabv3plus/` (4 notebooks) | Yes | 4 (Blowhole, Crack, Fray, Break) |
| HRNet (custom) | `research/defect_detection/hrnet/` (4 notebooks) | Yes | 4 (Blowhole, Crack, Fray, Break) |
| U-Net++ | `research/defect_detection/unet/` (note: confirm exact SMP mapping) | Yes | 3 documented (U-Net++ Blowhole absent) |
| U-Net | `research/defect_detection/unet/` (4 notebooks) | Research only | Not deployed as runtime checkpoint |
| Attention U-Net | `research/defect_detection/attention_unet/` (4 notebooks) | Research only | Not deployed as runtime checkpoint |

> Total documented runtime checkpoints: **22** (3 restoration + 4 super-resolution + 15 defect detection). Verify local availability with `python scripts/verify_assets.py`.
