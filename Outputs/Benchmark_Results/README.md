# AI Restoration Studio Benchmark Results

[← Outputs guide](../README.md) · [Main README](../../README.md)

This directory organizes retained results by model. Depending on the experiment, a model folder can contain:

- aggregate result CSV files;
- per-image metrics;
- training histories;
- training or validation curves;
- prediction grids and visual comparisons.

`MODEL_METRICS_COMPARISON.csv` consolidates reported experiment values. Before comparing models, verify that preprocessing, test images, output geometry, border policy, and metric implementations match.

The available model folders cover EDSR, ESRGAN, MIRNet-v2, MPRNet, NAFNet, RCAN, Restormer, SRCNN, and SwinIR.
