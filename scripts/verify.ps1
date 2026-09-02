$ErrorActionPreference = "Stop"

Write-Host "[1/4] Python compile check"
python -m compileall -q .\backend\app .\backend\tests

Write-Host "[2/4] Backend tests"
Push-Location .\backend
try {
    pytest --cache-clear -v
    Write-Host "[3/4] Alembic migration state"
    alembic heads
    alembic current
} finally {
    Pop-Location
}

Write-Host "[4/4] Frontend build"
Push-Location .\frontend
try {
    npm run build
} finally {
    Pop-Location
}

Write-Host "PlacementGenie verification completed successfully."
