# Downloads and Asset Integrity

Large binary files and model checkpoint archives are distributed outside ordinary Git commits via GitHub Releases.

## Verified Upstream Release Assets (`project-assets-v1`)

Source: https://github.com/ArviZuko/Inspector-AI-Industrial-Defect-Detection-and-Restoration/releases/tag/project-assets-v1

Verified via GitHub Releases API on `2026-12-30`:

| Asset | Size (bytes) | SHA-256 Digest | Target v2.0.0 Release Filename |
| --- | ---: | --- | --- |
| `model-weights-01.zip` | 1,389,784,168 | `864e220644c7e8ab1b18fd986df54db681a8b24c221deabc9947511c6fc0da97` | `model-weights-01.zip` |
| `model-weights-02.zip` | 638,524,042 | `c9344977cf38ac7bf42805076e031eac096cdf0fb83e8b020717f353fd0c54d3` | `model-weights-02.zip` |
| `Inspectra-AI-app.exe` | 1,244,869,940 | `73c84167226ef37eef87bffe6ae1c7c0a763d38f6cbf873af391cc4f459de3ee` | Rebuild as `AI-Restoration-Studio-v2.0.0-Windows.exe` |
| `Inspectra-AI-installer.exe` | 1,247,711,693 | `26f46b74c606ab0d1ad5e2c7b6f85528fcb7a2a0cf611d3f6609ba98d5b9d9d1` | Rebuild as `AI-Restoration-Studio-v2.0.0-Setup.exe` |

> **Publication Status**: Collaborative release binaries and model weight archives are **pending explicit redistribution confirmation** and have **not** been uploaded to `Omkadam01/AI-Restoration-Studio`. Rebuilding `AI-Restoration-Studio-v2.0.0-Windows.exe` and `AI-Restoration-Studio-v2.0.0-Setup.exe` from updated `src/app.py` requires downloading the model weights and compiling on a Python 3.10 x64 Windows environment.

## Missing Upstream Dataset Archives

Seven dataset archives documented upstream (`restoration-dataset-01..04.zip` and `super-resolution-dataset-01..03.zip`) are **not** present in the inspected release. See [DATASETS.md](DATASETS.md).
