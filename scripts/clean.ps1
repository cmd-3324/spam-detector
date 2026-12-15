# Remove Python caches under the repo (keeps models/ and data/).
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot

Get-ChildItem -Path $Root -Recurse -Directory -Force |
    Where-Object { $_.Name -in @("__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache") } |
    ForEach-Object {
        Remove-Item -LiteralPath $_.FullName -Recurse -Force
        Write-Host "Removed $($_.FullName)" -ForegroundColor Yellow
    }

Write-Host "Clean done." -ForegroundColor Green
