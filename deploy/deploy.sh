#!/bin/bash
set -e

cd /home/ubuntu/sprint-tracker-api

echo "Pulling latest code..."
git pull origin main

echo "Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt

echo "Applying database migrations..."
alembic upgrade head

echo "Restarting FastAPI service..."
sudo systemctl restart sprint-tracker

echo "Deployment complete!"
