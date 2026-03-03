# start_all.ps1
Write-Host "Launching Kosmos (Web + Celery Worker)..." -ForegroundColor Cyan

# Start Redis (Assumes it's installed and in PATH, common on Windows with WSL or Redis-for-Windows)
# If Redis isn't running, celery will wait/retry.

# Start Django in a new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", ".\start_web.ps1"

# Start Worker in current window
.\start_worker.ps1
