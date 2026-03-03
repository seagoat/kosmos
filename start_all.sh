#!/bin/bash
# start_all.sh
echo "Launching Kosmos (Web + Celery Worker)..."
./start_web.sh &
./start_worker.sh
