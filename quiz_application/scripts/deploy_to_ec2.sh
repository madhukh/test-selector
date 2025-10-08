#!/bin/bash

# EC2 FastAPI Deployment Script for TestSelector
# Run this after SSHing into the EC2 instance

set -e

echo "Starting FastAPI deployment for TestSelector..."

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11 and dependencies
sudo apt install -y python3.11 python3.11-venv python3.11-dev python3-pip
sudo apt install -y nginx supervisor git

# Create application directory
sudo mkdir -p /opt/testselector
sudo chown ubuntu:ubuntu /opt/testselector

# Clone the repository (we'll copy local files instead)
cd /opt/testselector

# Create Python virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Create requirements.txt if not exists
cat > requirements.txt << EOF
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-multipart==0.0.6
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
redis==5.0.1
httpx==0.25.2
python-dotenv==1.0.0
EOF

# Install Python packages
pip install --upgrade pip
pip install -r requirements.txt

# Create the FastAPI application
cat > main.py << 'PYTHON'
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import uuid
import json

app = FastAPI(title="TestSelector Quiz API", version="1.0.0")

# Configure CORS for WordPress site
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://orange-spider-630859.hostingersite.com", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (replace with Redis in production)
sessions = {}

class QuizStartResponse(BaseModel):
    session_id: str
    first_question: Dict[str, Any]

class AnswerSubmission(BaseModel):
    session_id: str
    question_id: int
    answer: str

class QuestionResponse(BaseModel):
    next_question: Optional[Dict[str, Any]]
    progress: float

@app.get("/")
async def root():
    return {"message": "TestSelector Quiz API", "status": "running"}

@app.post("/api/v1/quiz/start", response_model=QuizStartResponse)
async def start_quiz():
    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "answers": {},
        "current_question": 1,
        "completed": False
    }
    
    first_question = {
        "id": 1,
        "text": "What is your primary goal?",
        "options": ["Study Abroad", "Immigration", "Professional Certification", "Other"]
    }
    
    return QuizStartResponse(session_id=session_id, first_question=first_question)

@app.post("/api/v1/quiz/answer", response_model=QuestionResponse)
async def submit_answer(submission: AnswerSubmission):
    if submission.session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[submission.session_id]
    session["answers"][submission.question_id] = submission.answer
    
    # Question flow logic
    questions = {
        2: {
            "id": 2,
            "text": "Which country are you targeting?",
            "options": ["USA", "UK", "Canada", "Australia", "Germany", "Other"]
        },
        3: {
            "id": 3,
            "text": "What is your timeline?",
            "options": ["0-3 months", "3-6 months", "6-12 months", "12+ months"]
        },
        4: {
            "id": 4,
            "text": "What is your current English level?",
            "options": ["Beginner", "Intermediate", "Advanced", "Native/Fluent"]
        },
        5: {
            "id": 5,
            "text": "Do you prefer computer-based or paper-based tests?",
            "options": ["Computer-based", "Paper-based", "No preference"]
        },
        6: {
            "id": 6,
            "text": "What is your budget for test preparation?",
            "options": ["Under $100", "$100-500", "$500-1000", "Above $1000"]
        },
        7: {
            "id": 7,
            "text": "Have you taken any English tests before?",
            "options": ["Yes, TOEFL", "Yes, IELTS", "Yes, Other", "No"]
        }
    }
    
    current_q = submission.question_id
    next_q_id = current_q + 1
    
    if next_q_id <= 7:
        next_question = questions.get(next_q_id)
        progress = next_q_id / 7
    else:
        next_question = None
        progress = 1.0
        session["completed"] = True
    
    return QuestionResponse(next_question=next_question, progress=progress)

@app.get("/api/v1/quiz/results/{session_id}")
async def get_results(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = sessions[session_id]
    if not session.get("completed"):
        raise HTTPException(status_code=400, detail="Quiz not completed")
    
    # Simple recommendation logic
    answers = session["answers"]
    primary_goal = answers.get(1, "")
    country = answers.get(2, "")
    
    recommendations = []
    
    # Basic recommendation logic
    if country in ["USA", "Canada"]:
        recommendations.append({
            "test": "TOEFL iBT",
            "confidence": 0.92,
            "reasons": [
                "Most widely accepted in North America",
                "Preferred by US universities",
                "Available online and at test centers"
            ]
        })
    elif country == "UK":
        recommendations.append({
            "test": "IELTS Academic",
            "confidence": 0.95,
            "reasons": [
                "Required for UK visa applications",
                "Accepted by all UK universities",
                "IELTS UKVI required for some visa types"
            ]
        })
    else:
        recommendations.append({
            "test": "IELTS Academic",
            "confidence": 0.88,
            "reasons": [
                "Globally recognized",
                "Accepted in 140+ countries",
                "Available in computer and paper formats"
            ]
        })
    
    # Add Duolingo as alternative
    recommendations.append({
        "test": "Duolingo English Test",
        "confidence": 0.75,
        "reasons": [
            "Most affordable option ($59)",
            "Can be taken from home",
            "Results in 48 hours"
        ]
    })
    
    return {
        "recommendations": recommendations,
        "session_data": answers
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
PYTHON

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
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable Nginx site
sudo ln -sf /etc/nginx/sites-available/testselector /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl restart nginx

# Start the application
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start testselector

echo "Deployment complete! FastAPI is running on http://18.136.193.4"
echo "Test the API at: http://18.136.193.4/docs"