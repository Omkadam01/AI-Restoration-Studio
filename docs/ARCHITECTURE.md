# Architecture Overview

AI Restoration Studio v2.0 is a consolidated PyQt6 desktop application (`src/app.py`) combining neural image restoration, 2× super-resolution, semantic defect segmentation, quality estimation, SQLite persistence, and PDF report generation.

## Pipeline Architecture

```mermaid
flowchart TD
    UI["PyQt6 MainWindow<br/>Upload / Camera / Metadata / Decisions"]
    RES["Stage 1: Restoration<br/>MIRNet-v2 | MPRNet | NAFNet | Skip"]
    SR["Stage 2: 2x Super-Resolution<br/>ESRGAN | RCAN | SRCNN | SwinIR | Skip"]
    DET["Stage 3: Defect Detection<br/>SegFormer | DeepLabV3+ | HRNet | U-Net++"]
    QUAL["Quality Scoring<br/>PSNR / SSIM / MSE / MAE / BRISQUE / Sharpness"]
    DB["SQLite Session Storage<br/>%LOCALAPPDATA%/AIRestorationStudio/data"]
    PDF["ReportLab PDF Export<br/>2-Page Batch Summary (outputs/)"]

    UI --> RES
    RES --> SR
    SR --> DET
    RES --> QUAL
    SR --> QUAL
    DET --> UI
    QUAL --> UI
    UI --> DB
    DB --> PDF
```

## Automatic Model Selection Rules

1. **Restoration and Super-Resolution**:
   - Every available candidate checkpoint executes on the stage input.
   - If an aligned, same-size **clean reference image** is loaded for that stage, the candidate with the **highest SSIM** is selected.
   - Otherwise, the candidate with the **lowest BRISQUE** score is selected (embedded SVM inside `src/app.py`).
   - Super-resolution consumes the restored image when restoration succeeds, or the original image otherwise.
2. **Defect Detection**:
   - Detection consumes the latest successful enhancement stage (`super_resolution` → `restored` → `original`).
   - For each selected defect category, every available compatible candidate runs and the model with the highest **area-weighted detected-region confidence** is selected.
   - A candidate predicting zero defect regions receives a score of `0`.

> These selection rules are heuristic rankings based on perceptual quality estimates and model confidence scores — not ground-truth accuracy comparisons.

## Runtime Storage Separation

| Location | Contents |
| --- | --- |
| `<repo>/models/` (source) or `_MEIPASS/models/` (frozen) | Runtime `.pth` / `.pt` model checkpoints |
| `<repo>/outputs/` (source) or `<exe_dir>/outputs/` (frozen) | **PDF-only** exported batch summaries |
| `%LOCALAPPDATA%\AIRestorationStudio\outputs` | Writable fallback for frozen builds if install dir is read-only |
| `%LOCALAPPDATA%\AIRestorationStudio\data` | Internal SQLite session databases, captured images, and metadata JSON |

## Built-In Self-Test

Running `src/app.py --self-test <report.json>` executes offscreen (`QT_QPA_PLATFORM=offscreen`) using isolated temporary directories to validate:
- Loading and running a small forward pass through every discovered supported checkpoint.
- Finite outputs on all tested tensors.
- Embedded BRISQUE and SSIM computations.
- End-to-end synthetic inspection, two-page PDF generation, batch rollover (`EXE-001` → `EXE-002`), manual decision update, and PDF-only output directory hygiene.
