# AI Restoration Studio v2.0 — Windows Source Setup Script
# Usage: .\scripts\setup.ps1

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

Write-Host "=== AI Restoration Studio v2.0 Source Setup ===" -ForegroundColor Cyan

if (Get-Command py -ErrorAction SilentlyContinue) {
    py -3.10 -m venv .venv
} else {
    python -m venv .venv
}

$VenvPy = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPy)) {
    throw "Virtual environment Python not found at $VenvPy"
}

& $VenvPy -m pip install --upgrade pip
& $VenvPy -m pip install -r requirements.txt

Write-Host "`nSetup complete." -ForegroundColor Green
Write-Host "Next steps:"
Write-Host "  1. Download model weights:  & '$VenvPy' scripts\download_models.py"
Write-Host "  2. Verify assets:           & '$VenvPy' scripts\verify_assets.py"
Write-Host "  3. Launch application:      & '$VenvPy' src\app.py"
Write-Host "  4. Run self-test:           & '$VenvPy' src\app.py --self-test source-self-test.json"
