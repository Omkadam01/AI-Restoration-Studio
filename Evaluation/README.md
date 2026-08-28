# AI Restoration Studio Evaluation and Inference

[← Back to the main README](../README.md)

[`inference.py`](inference.py) provides reproducible command-line execution of the final Restormer and EDSR checkpoints.

## Modes

| Mode | Operation |
|---|---|
| `denoise` | Restormer same-resolution restoration only |
| `sr` | EDSR 2× super-resolution only |
| `full` | Restormer followed by EDSR 2× |

## Examples

```powershell
python Evaluation\inference.py --input sample.png --mode full
python Evaluation\inference.py --input degraded_images --mode denoise
python Evaluation\inference.py --input low_resolution_images --mode sr
```

Select a device or tile size when needed:

```powershell
python Evaluation\inference.py --input sample.png --device cpu --tile 256
```

## Reference metrics

Metrics are calculated only when aligned ground truth is explicitly supplied:

```powershell
python Evaluation\inference.py --input test_inputs --ground-truth test_targets --mode full
```

The utility can produce processed PNG images, per-image metrics, and a summary. Interpret PSNR, SSIM, MAE, MSE, and RMSE only when input/output geometry and pairing are valid.

## Reproduction checklist

- Pull all Git LFS checkpoints.
- Use the documented dataset split without subject/source leakage.
- Keep preprocessing and border handling identical across models.
- Record hardware, PyTorch version, device selection, tile size, and checkpoint hash.
- Review qualitative errors alongside aggregate metrics.
