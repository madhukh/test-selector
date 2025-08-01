# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an advanced English Test Recommendation Quiz application for study abroad students. It's a production-ready full-stack web application that provides personalized test recommendations (TOEFL, IELTS, PTE, Duolingo, IELTS UKVI) using an advanced database-driven recommendation engine with modern UI/UX design.

## Common Development Tasks

### Starting the Application
```bash
# Activate virtual environment
source venv/bin/activate

# Start FastAPI backend (development)
uvicorn main:app --reload

# Start with custom host/port
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Development Server Access
- Backend API: http://localhost:8000
- Frontend Quiz: http://localhost:8000/static/index.html
- API Documentation: http://localhost:8000/docs

### Testing Commands
```bash
# Health check
curl http://localhost:8000/api/health

# Test quiz submission
curl -X POST http://localhost:8000/api/submit-quiz -H "Content-Type: application/json" -d '{"country": "usa", "name": "Test", "email": "test@example.com"}'

# View captured leads
curl http://localhost:8000/api/leads
```

## Architecture

### Backend (main.py)
- **FastAPI** application with CORS enabled
- **In-memory storage** for quiz responses (easily upgradeable to database)
- **Recommendation engine** with country-specific logic
- **Lead capture system** with contact validation
- **ETS partnership integration** with discount codes and messaging

### Frontend (static/index.html)
- **Single-page application** with embedded CSS and JavaScript
- **Progressive quiz interface** with 7 steps maximum
- **Mobile-first responsive design** inspired by Galvanize Test Prep styling
- **Real-time form validation** and progress tracking
- **API integration** using fetch() for seamless backend communication

### Key Components
1. **Quiz Logic**: Branching questionnaire based on destination country
2. **Recommendation Engine**: Filters tests based on urgency, format preferences, and country requirements
3. **Lead Generation**: Captures name, email, and optional phone before showing results
4. **ETS Partnership Features**: Promotes TOEFL global acceptance and partner discounts

## Business Logic

### Quiz Flow
1. Country selection (determines base recommendations)
2. University awareness check (optional university input)
3. Timeline requirements (filters urgent vs. standard options)
4. Test format preference (computer vs. paper)
5. Test location input
6. Contact information capture
7. Personalized results display

### Recommendation Rules
- **UK**: Emphasizes IELTS UKVI and TOEFL acceptance
- **Canada/Australia**: Highlights TOEFL's 100% university acceptance
- **USA**: TOEFL preferred, with alternatives
- **Europe/Other**: Balanced recommendations with global acceptance notes

## Deployment Notes

The application is designed to run locally but is deployment-ready:
- Environment variables can be added for configuration
- Database integration ready (replace in-memory storage)
- Static files served through FastAPI (can be moved to CDN)
- CORS configured for cross-origin requests