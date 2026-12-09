param(
    [string]$BaseUrl = "http://127.0.0.1:8000/api"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root "backend\.venv\Scripts\python.exe"

if (-not (Test-Path $python)) {
    throw "backend/.venv not found. Run .\scripts\setup-backend.ps1 first."
}

$env:SMOKE_BASE_URL = $BaseUrl
& $python (Join-Path $PSScriptRoot "smoke_test.py")
exit $LASTEXITCODE
