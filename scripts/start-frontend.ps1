$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$frontend = Join-Path $root "frontend"
$nodeModules = Join-Path $frontend "node_modules"

if (-not (Test-Path $nodeModules)) {
    throw "frontend/node_modules not found. Run .\scripts\setup-frontend.cmd first."
}

$tmp = Join-Path $frontend ".tmp"
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
$env:TEMP = $tmp
$env:TMP = $tmp
$env:ESBUILD_TMPDIR = $tmp
$env:npm_config_cache = Join-Path $frontend ".npm-cache"

Set-Location $frontend
Write-Host "Frontend: http://127.0.0.1:5173"
Write-Host "API proxy: /api -> http://127.0.0.1:8000"
Write-Host "Press Ctrl+C to stop"
& npm.cmd run dev
