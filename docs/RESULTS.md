# Research and Benchmark Results

All metrics below are reproduced directly from the preserved CSV files without modification or fabrication.

> **Methodological Caveat**: Evaluation schemas, splits, and metric definitions differ across model families and repository versions. Do **not** treat metrics from different CSV schemas as directly comparable without re-running all models under a unified evaluation protocol.

## 1. Enhanced / v2.0 Repository Per-Model Result CSVs (`benchmarks/`)

### Restoration

| Model | Params | PSNR (dB) | SSIM | MAE | MSE | RMSE | BRISQUE | NIQE | PIQE | FSIM | Avg Latency (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MIRNet-v2 | 1,485,281 | 20.289 | 0.8590 | 0.0693 | 0.0171 | 0.1156 | 28.886 | 6.456 | 34.013 | 0.8335 | 0.682 |
| MPRNet | 322,503 | 20.609 | 0.5574 | 0.0664 | 0.0163 | 0.1127 | 26.558 | 6.186 | 32.791 | 0.8380 | 0.243 |
| NAFNet | 29,160,481 | 20.429 | 0.8637 | 0.0648 | 0.0160 | 0.1126 | 34.197 | 6.474 | 38.940 | 0.8350 | 0.613 |

### Super-Resolution (2×)

| Model | Params | PSNR (dB) | SSIM | LPIPS | BRISQUE | Latency | Best Epoch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ESRGAN | 5,978,177 | 25.977 | 0.6859 | 0.1080 | — | 684.0 ms | 51 |
| RCAN | 4,092,297 | 28.918 | 0.7197 | 0.1432 | — | 472.2 ms | 159 |
| SRCNN | 57,281 | 26.116 | 0.9697 | — | 45.481 | 23.8 ms | — |

## 2. Historical v1.0 Comparison (`MODEL_METRICS_COMPARISON.csv`)

From original Repository A (`Outputs/Benchmark_Results/`):

| Model | Task | Epochs | PSNR (dB) | SSIM | MAE | MSE | RMSE | Val Loss | LPIPS |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| EDSR | 2× Super-Resolution | 276 | 29.307 | 0.9822 | 0.0271 | 0.0020 | 0.0443 | 0.0272 | — |
| ESRGAN | 2× Super-Resolution | 51 | 27.911 | 0.6800 | — | — | — | 0.0352 | 0.0 |
| MIRNet-v2 | Denoising | 100 | 20.542 | 0.8627 | 0.0653 | 0.0156 | 0.1250 | 0.0656 | — |
| MPRNet | Denoising | 77 | 20.912 | 0.5817 | 0.0643 | 0.0156 | 0.1250 | 0.0643 | — |
| NAFNet | Denoising | 100 | 20.429 | 0.8637 | 0.0648 | 0.0160 | 0.1126 | 0.0624 | — |
| RCAN | 2× Super-Resolution | 159 | 29.247 | 0.7139 | — | — | — | 0.0308 | 0.0 |
| Restormer | Denoising | 96 | 25.993 | 0.6429 | — | — | — | 0.0487 | 0.3068 |
| SRCNN | 2× Super-Resolution | 258 | 26.092 | 0.9695 | 0.0307 | 0.0031 | 0.0559 | 0.0308 | — |
| SwinIR | 2× Super-Resolution | 90 | 26.392 | 0.7402 | 0.0302 | 0.0030 | 0.0511 | 0.0354 | — |

### Notable Recorded Discrepancies Preserved for Transparency

- **Restormer**: `MODEL_METRICS_COMPARISON.csv` records PSNR `25.993 dB` / SSIM `0.6429` / LPIPS `0.3068`, whereas `Restormer/restormer_results.csv` records PSNR `20.814 dB` / SSIM `0.5583` / LPIPS `0.4085` (1,584.6 ms/image, 325,249 params, epoch 96).
- **EDSR**: `MODEL_METRICS_COMPARISON.csv` records PSNR `29.307 dB` / SSIM `0.9822`, whereas `EDSR/results.csv` records PSNR `29.355 dB` / SSIM `0.9819` (1,367,553 params, 0.105 s/image, FSIM `0.9894`).
- **SwinIR**: `SwinIR/results.csv` records PSNR `26.392 dB` / SSIM `0.7402` (515,281 params, 0.700 s/image, FSIM `0.9869`, epoch 90), matching the v1.0 comparison table.
