# AI Restoration Studio Models

[← Back to the main README](../README.md)

This directory contains the verified notebooks and PyTorch checkpoints retained from the **AI Restoration Studio** experiments.

## Deployed pipeline

```text
Degraded input → Restormer restoration → EDSR 2× super-resolution → enhanced output
```

| Checkpoint | Task | Status |
|---|---|---|
| `Final_Selected_Models/Restormer/Restormer_weights.pth` | Same-resolution denoising/restoration | Final deployed restoration checkpoint |
| `Final_Selected_Models/EDSR/EDSR_weights.pth` | 2× super-resolution | Final deployed super-resolution checkpoint |

Each final-model folder also contains the corresponding training notebook used as a reproducibility artifact.

## Restoration checkpoints

| Model | Checkpoint | Task and role |
|---|---|---|
| MIRNet-v2 | `Restoration_Models/MIRNet_v2/MIRNet_v2_weights.pth` | Multi-scale same-resolution restoration benchmark |
| MPRNet | `Restoration_Models/MPRNet/MPRNet_weights.pth` | Multi-stage progressive restoration benchmark |
| NAFNet | `Restoration_Models/NAFNet/NAFNet_weights.pth` | Efficient nonlinear-activation-free restoration benchmark |
| Restormer | `Final_Selected_Models/Restormer/Restormer_weights.pth` | Transformer-based final restoration stage |

## Super-resolution checkpoints

| Model | Checkpoint | Task and role |
|---|---|---|
| SRCNN | `Super_Resolution_Models/SRCNN/SRCNN_weights.pth` | Lightweight convolutional 2× SR baseline |
| EDSR | `Final_Selected_Models/EDSR/EDSR_weights.pth` | Final reconstruction-oriented 2× SR stage |
| RCAN | `Super_Resolution_Models/RCAN/RCAN_weights.pth` | Channel-attention 2× SR benchmark |
| ESRGAN | `Super_Resolution_Models/ESRGAN/ESRGAN_weights.pth` | Perceptual/GAN 2× SR benchmark |
| SwinIR | `Super_Resolution_Models/SwinIR/SwinIR_weights.pth` | Transformer-based 2× SR benchmark |

## Notebook and checkpoint pairing

Every model directory contains an available `.ipynb` training/evaluation notebook and its `.pth` checkpoint. Notebook implementations may use different preprocessing, crop, border, or metric conventions; use a harmonized evaluation protocol before ranking models.

## Git LFS requirements

PyTorch checkpoints are binary release artifacts. Track them with Git LFS rather than ordinary Git:

```powershell
git lfs install
git lfs track "*.pth"
git add .gitattributes
```

After cloning, confirm that checkpoint content is present rather than an LFS pointer:

```powershell
git lfs pull
git lfs ls-files
```

Do not edit, recompress, or rename checkpoints without updating the application, evaluation paths, documentation, and release checksums.

## Reproducibility guidance

- Use the published dataset manifests and shared source-level split.
- Record dependency versions, device, random seed, and preprocessing policy.
- Evaluate all checkpoints on the same immutable test set.
- Report class-independent image metrics together with qualitative failure cases.
- Preserve the original image alongside every restored output.
