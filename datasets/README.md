# Datasets

## 1. Included: Defect Detection Dataset (4 Classes)

Under `datasets/defect_detection/`:

| Folder | Defect Class | Splits | Annotation Format |
| --- | --- | --- | --- |
| `0_blowhole/` | Blowhole | `train`, `valid`, `test` | COCO (`_annotations.coco.json`) |
| `1_crack/` | Crack | `train`, `valid`, `test` | COCO (`_annotations.coco.json`) |
| `2_fray/` | Fray | `train`, `valid`, `test` | COCO (`_annotations.coco.json`) |
| `3_break/` | Break | `train`, `valid`, `test` | COCO (`_annotations.coco.json`) |

Original Roboflow attribution files (`README.dataset.txt`, `README.roboflow.txt`) are preserved alongside the annotations.

## 2. Original v1.0 Restoration Dataset (External)

The Version 1.0 restoration dataset is hosted on Kaggle:

- https://www.kaggle.com/datasets/omkadam05/semicon-v2-dual-dataset

Do **not** treat this dataset as an automatic drop-in replacement for the enhanced project's restoration or super-resolution archives without first verifying image pairing, splits, and preprocessing compatibility.

## 3. Unavailable Enhanced Release Archives

The following 7 archives were referenced in the upstream `DOWNLOADS.md`, but were **not present** in the inspected GitHub Release (`project-assets-v1`) and were **not found** in local project backups (`Downloads`, `Desktop`, `D:\Om's Lab Backup`):

- `restoration-dataset-01.zip` (1,403.5 MiB, 2,532 files)
- `restoration-dataset-02.zip` (1,407.7 MiB, 2,504 files)
- `restoration-dataset-03.zip` (1,407.8 MiB, 2,633 files)
- `restoration-dataset-04.zip` (343.5 MiB, 649 files)
- `super-resolution-dataset-01.zip` (1,404.8 MiB, 2,849 files)
- `super-resolution-dataset-02.zip` (1,408.3 MiB, 4,974 files)
- `super-resolution-dataset-03.zip` (68.9 MiB, 495 files)

No placeholder archives have been created. See [datasets/manifest.json](manifest.json) for machine-readable status metadata.
