# Runtime Model Checkpoints

Large model weights are distributed via GitHub Releases rather than committed directly to Git history.

## Expected Directory Layout

```text
models/
├── manifest.json
├── restoration/
│   ├── MIRNet_v2_weights.pth
│   ├── MPRNet_weights.pth
│   └── NAFNet_weights.pth
├── super_resolution/
│   ├── ESRGAN_weights.pth
│   ├── RCAN_weights.pth
│   ├── SRCNN_weights.pth
│   └── SwinIR_weights.pth
├── Blowhole/
├── crack/
├── fray/
└── break/
```

The enhanced v2.0 desktop application documents **22 runtime checkpoints**:
- 3 restoration checkpoints (MIRNet-v2, MPRNet, NAFNet)
- 4 super-resolution checkpoints (ESRGAN, RCAN, SRCNN, SwinIR)
- 15 defect-detection checkpoints (SegFormer, DeepLabV3+, HRNet, U-Net++ across Blowhole, Crack, Fray, and Break; U-Net++ Blowhole is absent)

> Note: U-Net and Attention U-Net are retained under `research/defect_detection/` as research notebooks and are **not** deployed runtime models. Restormer and EDSR from v1.0 are preserved under `research/` and in the historical v1.0 Git LFS history.

## Downloading and Verifying

Use the idempotent downloader script (HTTPS, retries, SHA-256 verification, safe extraction):

```powershell
python scripts/download_models.py
python scripts/verify_assets.py
```

Check `models/manifest.json` for exact filenames, byte sizes, SHA-256 digests, and archive source URLs. Do not load checkpoints from untrusted sources.
