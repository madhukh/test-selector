#!/bin/bash

# Deploy existing elt-selector app to EC2
# This copies your actual working code to the server

set -e

echo "Deploying existing elt-selector application..."

# Copy all application files to EC2
scp -r -i ~/aws/dev.pem \
    /Users/sriram/galvanize_projects/elt-selector/{main.py,recommendation_engine.py,requirements.txt,static,data,database} \
    ubuntu@18.136.193.4:~/

# SSH and set up the application
ssh -i ~/aws/dev.pem ubuntu@18.136.193.4 << 'ENDSSH'
    # Install dependencies if not already done
    sudo apt update
    sudo apt install -y python3-pip python3-venv nginx supervisor
    
    # Create app directory
    sudo mkdir -p /opt/testselector
    sudo cp -r ~/{main.py,recommendation_engine.py,requirements.txt,static,data,database} /opt/testselector/
    sudo chown -R ubuntu:ubuntu /opt/testselector
    
    # Set up Python environment
    cd /opt/testselector
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    
    # Create supervisor config
    sudo tee /etc/supervisor/conf.d/testselector.conf << EOF
[program:testselector]
command=/opt/testselector/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
directory=/opt/testselector
user=ubuntu
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/testselector.log
environment=PATH="/opt/testselector/venv/bin",PYTHONPATH="/opt/testselector"
EOF
    
    # Configure Nginx
    sudo tee /etc/nginx/sites-available/testselector << EOF
server {
    listen 80;
    server_name _;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host \$host;
        proxy_cache_bypass \$http_upgrade;
    }
}
EOF
    
    # Enable site
    sudo ln -sf /etc/nginx/sites-available/testselector /etc/nginx/sites-enabled/
    sudo rm -f /etc/nginx/sites-enabled/default
    sudo nginx -t && sudo systemctl restart nginx
    
    # Start application
    sudo supervisorctl reread
    sudo supervisorctl update
    sudo supervisorctl restart testselector
    
    echo "Deployment complete!"
ENDSSH