# Create .venv (if missing) and install root requirements.
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Test-Path ".venv")) {
    Write-Host "Creating .venv ..." -ForegroundColor Cyan
    python -m venv .venv
}

$pip = Join-Path $Root ".venv\Scripts\pip.exe"
& $pip install --upgrade pip
& $pip install -r requirements.txt
Write-Host "Bootstrap done." -ForegroundColor Green
