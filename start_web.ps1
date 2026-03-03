# start_web.ps1
Write-Host "Starting Django Web Server..." -ForegroundColor Green
uv run manage.py runserver
