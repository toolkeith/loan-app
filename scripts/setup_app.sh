#!/bin/bash
set -e

# setup_app.sh
# Provisions a fresh Ubuntu VM for the Flask Application

APP_DIR="/opt/loan-app"
REPO_URL="https://github.com/toolkeith/loan-app.git" # Example URL

echo ">>> Updating system..."
sudo apt-get update && sudo apt-get upgrade -y

echo ">>> Installing dependencies..."
sudo apt-get install -y python3-pip python3-venv nginx git mysql-client

echo ">>> Setting up application directory..."
sudo mkdir -p $APP_DIR
sudo chown -R $USER:$USER $APP_DIR

# Clone if empty, pull if exists
if [ -d "$APP_DIR/.git" ]; then
    echo ">>> Repo exists, pulling..."
    cd $APP_DIR && git pull
else
    echo ">>> Cloning repo..."
    # In a real scenario, you'd use the actual repo URL.
    # For this portfolio project, we assume the files are copied or synced.
    echo "This is a placeholder for git clone. Ensure files are in $APP_DIR"
fi

echo ">>> Setting up Virtualenv..."
cd $APP_DIR/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

echo ">>> Configuring Nginx..."
sudo cp $APP_DIR/infra/nginx/app_server.conf /etc/nginx/sites-available/loan-app
sudo ln -sf /etc/nginx/sites-available/loan-app /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo systemctl restart nginx

echo ">>> Configuring Systemd..."
sudo cp $APP_DIR/infra/systemd/loan-app.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable loan-app
sudo systemctl start loan-app

echo ">>> Setup Complete!"
