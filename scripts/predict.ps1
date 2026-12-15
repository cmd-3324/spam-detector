# Run the interactive (or one-shot) predictor.
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$python = if (Test-Path ".venv\Scripts\python.exe") {
    ".venv\Scripts\python.exe"
} else {
    "python"
}

& $python "src\spam_detector\predict.py" @args
exit $LASTEXITCODE
