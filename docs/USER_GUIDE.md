# User Guide

## Batch Setup and Metadata

1. Enter **Worker ID**, **Batch Number**, and **Product ID** (all required before inspection).
2. Set **Samples in Batch** to a positive integer. Once samples are collected for the active batch, capacity is locked until rollover.
3. Sample counters start fresh each time the application launches; prior saved records remain archived in `%LOCALAPPDATA%\AIRestorationStudio\data`.

## Running an Inspection

1. Select a restoration option: **Choose Best Model (Automatic)**, a specific model (MIRNet-v2, MPRNet, NAFNet), or skip.
2. Select a 2× super-resolution option: **Choose Best Model (Automatic)**, a specific model (ESRGAN, RCAN, SRCNN, SwinIR), or skip.
3. Select one or more defect categories (**Blowhole**, **Crack**, **Fray**, **Break**) using checkboxes or **Choose All** / **Clear All**.
4. Choose **Choose Best Model (Automatic)** or a specific detection family (SegFormer, DeepLabV3+, HRNet, U-Net++).
5. Upload an image or capture from the camera, then click **Run Inspection**.
6. Review the four synchronized panels (original, restored, super-resolution, combined defect detection). Use **Zoom in**, **Zoom out**, **Fit**, and drag-to-pan.
7. Toggle defect legend buttons to filter displayed overlays without rerunning inference.

## Quality Metrics and Clean References

Open **View Metrics** to inspect PSNR, SSIM, MSE, MAE, BRISQUE, sharpness, entropy, contrast, and stage processing time.

- **PSNR, SSIM, MSE, and MAE** require an aligned, same-size clean reference image loaded via **Load clean reference** for the target stage.
- **Super-resolution references** must match the 2× output dimensions.
- **BRISQUE** is computed without a reference using the embedded SVM model (lower is preferred during automatic selection).

## Manual Inspector Decisions and Batch Rollover

- After inspection finishes, select **Accepted**, **Rejected**, or **Needs Review**. These are strictly manual human decisions.
- Re-inspecting the current sample updates its saved record without inflating the captured sample count.
- Once saved inspection results reach **Samples in Batch**, the app writes a two-page PDF summary automatically to `outputs/` and increments the batch number (e.g., `LOT001` → `LOT002`).

## Two-Page PDF Batch Summary

- **Page 1**: Planned/captured/inspected/pending counts, manual decision totals, warnings/failures, defect region totals, inspected samples per class, mean regions per inspected sample, mean detected-region confidence, and average processing times.
- **Page 2**: Average restoration and super-resolution metrics, valid finite measurement counts (`Valid N`), coverage, scale factors, and pixel-count increase.
