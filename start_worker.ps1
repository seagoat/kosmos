# start_worker.ps1
Write-Host "Starting Celery Worker..." -ForegroundColor Green
# Using -P solo for Windows stability
uv run celery -A kosmos worker -l info -P solo
