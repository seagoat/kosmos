#!/bin/bash
# start_worker.sh
echo "Starting Celery Worker..."
uv run celery -A kosmos worker -l info
