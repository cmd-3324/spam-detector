# Train the spam detector from repo root (path-independent).
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$python = if (Test-Path ".venv\Scripts\python.exe") {
    ".venv\Scripts\python.exe"
} else {
    "python"
}

& $python "src\spam_detector\train.py" @args
exit $LASTEXITCODE
