#!/bin/bash
set -e

# deploy_app.sh
# Updates the application code and restarts services

APP_DIR="/opt/loan-app"

echo ">>> Pulling latest code..."
cd $APP_DIR
git pull origin main

echo ">>> Updating dependencies..."
cd $APP_DIR/backend
source venv/bin/activate
pip install -r requirements.txt

echo ">>> Applying migrations..."
export FLASK_APP=run.py
flask db upgrade

echo ">>> Restarting Service..."
sudo systemctl restart loan-app

echo ">>> Deployment Complete!"
