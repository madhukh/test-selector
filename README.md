# English Test Recommendation Quiz

A personalized quiz application that recommends the best English proficiency test (TOEFL, IELTS, PTE, Duolingo, IELTS UKVI) for students planning to study abroad.

## Features

- 🎯 **Personalized Recommendations**: AI-driven logic based on destination country, timeline, and preferences
- 📱 **Mobile-First Design**: Responsive interface optimized for all devices
- 🚀 **Fast & Lightweight**: Single-page application with embedded CSS/JS
- 💼 **Lead Generation**: Captures contact information for follow-up
- 🎓 **Educational**: Breaks myths about test acceptance and provides valuable insights
- 💰 **Partner Benefits**: Includes ETS partner discount codes

## Technology Stack

- **Backend**: FastAPI (Python)
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Data Storage**: In-memory (easily upgradeable to database)
- **Styling**: Custom CSS with mobile-first approach

## Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone and navigate to the project directory**
   ```bash
   cd elt-selector
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the FastAPI backend**
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at: http://localhost:8000

2. **Access the quiz interface**
   Open your browser and go to: http://localhost:8000/static/index.html

### API Endpoints

- `GET /` - API information
- `POST /api/submit-quiz` - Submit quiz responses and get recommendations
- `GET /api/leads` - View captured leads (admin)
- `GET /api/health` - Health check

## Quiz Logic

The recommendation engine considers:

1. **Destination Country**: Tailored test preferences by country
2. **Timeline**: Filters out tests that don't meet urgency requirements
3. **Test Format**: Computer vs. paper-based preferences
4. **University Requirements**: Custom notes for specific institutions

### Country-Specific Recommendations

- **UK**: IELTS UKVI, TOEFL iBT (emphasizes TOEFL UK acceptance)
- **Canada**: TOEFL iBT, IELTS, PTE (highlights TOEFL's 100% Canadian acceptance)
- **Australia**: TOEFL iBT, IELTS, PTE (notes 2024 visa updates)
- **USA**: TOEFL iBT (preferred), IELTS, Duolingo
- **Europe**: TOEFL iBT, IELTS, Duolingo
- **Other**: TOEFL iBT, IELTS

## Lead Generation

The quiz captures:
- Full name (required)
- Email address (required)
- Phone number (optional)
- All quiz responses for lead qualification

Leads are stored in memory and logged to console. Easy to integrate with CRM systems.

## ETS Partnership Features

- Subtle messaging about TOEFL's global acceptance
- Partner discount code: **GALVANIZE2025**
- Educational content breaking common TOEFL myths

## Customization

### Modifying Quiz Questions
Edit the HTML structure in `static/index.html` and update the logic in `main.py`

### Styling Changes
Update the embedded CSS in `static/index.html`

### Recommendation Logic
Modify the `get_test_recommendations()` function in `main.py`

## Deployment Ready

The application is ready for deployment with minimal changes:
- Use environment variables for configuration
- Add database integration
- Implement proper logging
- Add authentication for admin endpoints

## Project Structure

```
elt-selector/
├── main.py              # FastAPI backend with quiz logic
├── static/
│   └── index.html       # Complete frontend (HTML/CSS/JS)
├── requirements.txt     # Python dependencies
├── venv/               # Virtual environment
└── README.md           # This file
```

## Development

### Testing the API
```bash
# Health check
curl http://localhost:8000/api/health

# Submit quiz (example)
curl -X POST http://localhost:8000/api/submit-quiz \
  -H "Content-Type: application/json" \
  -d '{"country": "usa", "name": "Test User", "email": "test@example.com"}'
```

### Local Development
The application uses hot-reload for both frontend and backend development.

## License

This project is proprietary software developed for Galvanize Test Prep.