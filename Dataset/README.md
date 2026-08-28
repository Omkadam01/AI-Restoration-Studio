# AI Restoration Studio Dataset

[← Back to the main README](../README.md)

The **AI Restoration Studio Dual Restoration Dataset** supports supervised image restoration and 2× super-resolution experiments on grayscale microscopy and semiconductor imagery. Historical archive names containing `SEMICON v2` are retained only when required to match published files and experiment manifests; the current project branding is **AI Restoration Studio**.

## Dataset download

**Google Drive:** [https://drive.google.com/file/d/1l88Kwbt7NwBfuKtLiazW4QC5Yq59tPTm/view?usp=sharing](https://drive.google.com/file/d/1l88Kwbt7NwBfuKtLiazW4QC5Yq59tPTm/view?usp=sharing)

> Due to GitHub storage limitations, the complete dataset is distributed externally. Download the full dataset using the Google Drive link above.

The approximately 7 GB ZIP is a local distribution artifact and must not be committed to the public repository. Extract downloaded data outside the repository or inside a locally ignored working directory.

## Purpose

The dataset provides paired samples for two tasks:

| Task | Input | Target | Purpose |
|---|---|---|---|
| Restoration | Degraded 1024×768 image | Clean 1024×768 image | Learn same-resolution noise and degradation removal |
| 2× super-resolution | 512×384 low-resolution image | 1024×768 high-resolution image | Learn spatial reconstruction at twice the linear resolution |

## Verified dataset summary

- Paired source images: **4,158**
- Training samples: **2,910**
- Validation samples: **831**
- Test samples: **417**
- Split policy: shared, deterministic source-level identities across tasks
- Super-resolution degradation: bicubic 2× downsampling
- Restoration degradation families: linewidth/CD bias, corner rounding, beam astigmatism, barrel distortion, pincushion distortion, vignetting, gamma adjustment, charging streaks, speckle noise, salt-and-pepper noise, and Gaussian noise

## Expected extracted structure

Exact directory names can vary by distribution version. Preserve the published manifests and paired relative filenames.

```text
AI_Restoration_Studio_Dataset/
├── restoration/
│   ├── train/{degraded,clean}/
│   ├── validation/{degraded,clean}/
│   └── test/{degraded,clean}/
└── super_resolution_x2/
    ├── train/{lr,hr}/
    ├── validation/{lr,hr}/
    └── test/{lr,hr}/
```

## Data handling guidance

1. Keep the archive outside Git.
2. Verify downloaded-file integrity when a checksum is supplied by the distributor.
3. Do not regenerate random splits; use the documented source-level split.
4. Confirm that each input has exactly one matching target before training or evaluation.
5. Record any filtering, resizing, cropping, or normalization applied in derived experiments.

## Audit report

The [Dataset Audit Report](Report/Dataset_Audit_Report.pdf) records the retained integrity, geometry, degradation, and training-readiness review. See [Report/README.md](Report/README.md) for scope and interpretation.

## Provenance and use

Project documentation traces source imagery to NFFA-Europe resources. Dataset users are responsible for confirming the authoritative source license, redistribution terms, attribution requirements, and any restrictions that apply to derived data.
