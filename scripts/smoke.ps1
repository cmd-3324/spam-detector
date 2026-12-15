# Train once, then run two one-shot predictions (sanity check).
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

& "$PSScriptRoot\train.ps1"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& "$PSScriptRoot\predict.ps1" "WINNER!! Free prize claim now call this number"
& "$PSScriptRoot\predict.ps1" "Hey, are we still meeting for lunch tomorrow?"
Write-Host "Smoke finished." -ForegroundColor Green
