# AI Restoration Studio Outputs

[← Back to the main README](../README.md)

This directory contains retained benchmark evidence, training histories, screenshots, qualitative comparisons, and the desktop-application demonstration video.

## Directory contents

| Path | Contents |
|---|---|
| `Benchmark_Results/` | Model-specific result tables, per-image metrics, histories, curves, and prediction grids |
| `Benchmark_Results/MODEL_METRICS_COMPARISON.csv` | Consolidated reported model values |
| `Output_Imgs/Test_Outputs/` | Model-labelled representative test comparisons |
| `App demonstration video.mp4` | Short desktop-application workflow demonstration |

See the [benchmark guide](Benchmark_Results/README.md) and [image-output guide](Output_Imgs/README.md).

## Example outputs

### Restormer restoration

![Restormer comparison](Output_Imgs/Test_Outputs/Restormer_test_comparison.png)

### EDSR 2× super-resolution

![EDSR comparison](Output_Imgs/Test_Outputs/EDSR_test_comparison.png)

### Additional retained comparisons

- [MIRNet-v2](Output_Imgs/Test_Outputs/MIRNet_v2_test_comparison.png)
- [MPRNet](Output_Imgs/Test_Outputs/MPRNet_test_comparison.png)
- [NAFNet](Output_Imgs/Test_Outputs/NAFNet_test_comparison.png)
- [SRCNN](Output_Imgs/Test_Outputs/SRCNN_test_comparison.png)
- [RCAN](Output_Imgs/Test_Outputs/RCAN_test_comparison.png)
- [ESRGAN](Output_Imgs/Test_Outputs/ESRGAN_test_comparison.png)

## Benchmark interpretation

Metrics collected from independently authored notebooks may differ in image normalization, crop policy, border removal, SSIM implementation, or model-selection criteria. Treat `MODEL_METRICS_COMPARISON.csv` as retained experiment evidence, not a definitive ranking, unless the evaluation protocol has been harmonized.

## Generating new outputs

Use [`Evaluation/inference.py`](../Evaluation/inference.py) and write new results to a separate run directory. Record the checkpoint hash, dataset version, device, dependency versions, and command used. Never overwrite retained benchmark evidence without preserving provenance.
