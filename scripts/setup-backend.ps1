param(
    [string]$IndexUrl = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$backend = Join-Path $root "backend"
$venvPython = Join-Path $backend ".venv\Scripts\python.exe"

Write-Host "==> Checking Python 3.12"
py -3.12 --version

if (-not (Test-Path $venvPython)) {
    Write-Host "==> Creating backend/.venv"
    py -3.12 -m venv (Join-Path $backend ".venv")
}

$pipArgs = @(
    "-m", "pip", "install",
    "-r", (Join-Path $backend "requirements-dev.txt"),
    "--disable-pip-version-check"
)

if ($IndexUrl) {
    $pipArgs += @("-i", $IndexUrl)
    $hostName = ([Uri]$IndexUrl).Host
    if ($hostName) {
        $pipArgs += @("--trusted-host", $hostName)
    }
}

Write-Host "==> Installing backend dependencies"
& $venvPython @pipArgs

Write-Host "==> Verifying imports"
& $venvPython -c "import fastapi, sklearn, numpy, pandas, pydantic, pytest, httpx; print('backend dependencies OK')"

Write-Host ""
Write-Host "Setup complete."
Write-Host "Start backend: .\scripts\start-backend.ps1"
Write-Host "Run tests:     cd backend; .\.venv\Scripts\python.exe -m pytest -q"
