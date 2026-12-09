param(
    [string]$Registry = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$frontend = Join-Path $root "frontend"
$cache = Join-Path $frontend ".npm-cache"

if (-not (Test-Path $frontend)) {
    throw "frontend directory not found."
}

New-Item -ItemType Directory -Force -Path $cache | Out-Null
$env:npm_config_cache = $cache
$env:npm_config_logs_dir = Join-Path $cache "logs"
New-Item -ItemType Directory -Force -Path $env:npm_config_logs_dir | Out-Null

$installArgs = @("install", "--no-audit", "--no-fund")
if ($Registry) {
    $installArgs += @("--registry", $Registry)
}

Set-Location $frontend
Write-Host "==> Installing frontend dependencies"
& npm.cmd @installArgs

Write-Host ""
Write-Host "Frontend setup complete."
Write-Host "Start frontend: .\scripts\start-frontend.cmd"
