# Downloads and Asset Integrity

All release binaries, model weight archives, and checksums are hosted under GitHub Releases for `Omkadam01/AI-Restoration-Studio`:

- **Release page**: https://github.com/Omkadam01/AI-Restoration-Studio/releases/tag/v2.0.0

## Verified v2.0.0 Release Assets

| Asset | Size (bytes) | Size (MiB) | SHA-256 Digest | Download URL |
| --- | ---: | ---: | --- | --- |
| `AI-Restoration-Studio-v2.0.0-Windows.exe` | 1,175,943,899 | 1,121.47 | `52f1da7ad73eb545c0fec19ba1937462326dce0855670b9a0942596e4aa906d7` | https://github.com/Omkadam01/AI-Restoration-Studio/releases/download/v2.0.0/AI-Restoration-Studio-v2.0.0-Windows.exe |
| `AI-Restoration-Studio-v2.0.0-Setup.exe` | 1,175,520,383 | 1,121.06 | `e39b487a1962aabf544d7ffd36a88747d810971c61272eb3b7d4efbbe5046fcb` | https://github.com/Omkadam01/AI-Restoration-Studio/releases/download/v2.0.0/AI-Restoration-Studio-v2.0.0-Setup.exe |
| `model-weights-01.zip` | 1,389,784,168 | 1,325.40 | `864e220644c7e8ab1b18fd986df54db681a8b24c221deabc9947511c6fc0da97` | https://github.com/Omkadam01/AI-Restoration-Studio/releases/download/v2.0.0/model-weights-01.zip |
| `model-weights-02.zip` | 638,524,042 | 608.94 | `c9344977cf38ac7bf42805076e031eac096cdf0fb83e8b020717f353fd0c54d3` | https://github.com/Omkadam01/AI-Restoration-Studio/releases/download/v2.0.0/model-weights-02.zip |
| `SHA256SUMS.txt` | — | — | See release | https://github.com/Omkadam01/AI-Restoration-Studio/releases/download/v2.0.0/SHA256SUMS.txt |

## Quick Download & Verification (Source Mode)

```powershell
.\.venv\Scripts\python.exe scripts\download_models.py
.\.venv\Scripts\python.exe scripts\verify_assets.py
```

Both Windows binaries were rebuilt from commit `09b1192` and verified with `--self-test` across all **22/22** bundled runtime checkpoints, including silent per-user install, installed-EXE SHA-256 verification, uninstall, and user-data preservation checks.

## Missing Upstream Dataset Archives

Seven dataset archives documented upstream (`restoration-dataset-01..04.zip` and `super-resolution-dataset-01..03.zip`) are unavailable in the upstream release and local backups. See [DATASETS.md](DATASETS.md).
