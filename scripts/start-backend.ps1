$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$venvPython = Join-Path $backend ".venv\Scripts\python.exe"

if (-not (Test-Path $venvPython)) {
    throw "backend/.venv not found. Run .\scripts\setup-backend.ps1 first."
}

Set-Location $backend
Write-Host "FastAPI: http://127.0.0.1:8000"
Write-Host "Swagger: http://127.0.0.1:8000/docs"
Write-Host "Press Ctrl+C to stop"
& $venvPython -m uvicorn app.main:app --host 127.0.0.1 --port 8000
