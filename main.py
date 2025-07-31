from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="English Test Recommendation Quiz", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Mount data files
app.mount("/data", StaticFiles(directory="data"), name="data")

# In-memory storage for quiz responses
quiz_responses = []

# Pydantic models
class QuizResponse(BaseModel):
    country: Optional[str] = None
    knows_universities: Optional[bool] = None
    target_universities: Optional[str] = None
    test_urgency: Optional[str] = None
    test_mode: Optional[str] = None
    test_location: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class UserLead(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    quiz_responses: Dict[str, Any]

# Quiz logic and recommendation engine
def get_test_recommendations(responses: Dict[str, Any]) -> Dict[str, Any]:
    """Generate test recommendations based on quiz responses"""
    country = responses.get("country", "").lower()
    urgency = responses.get("test_urgency", "")
    mode = responses.get("test_mode", "")
    
    # Base recommendations by country
    recommendations = []
    notes = []
    
    if country == "uk":
        recommendations = ["IELTS UKVI", "TOEFL iBT"]
        notes.append("TOEFL is accepted by 100% of UK universities and valid for UK visas")
        notes.append("IELTS UKVI is specifically designed for UK visa applications")
    elif country == "canada":
        recommendations = ["TOEFL iBT", "IELTS", "PTE"]
        notes.append("TOEFL is accepted by 100% of Canadian universities")
        notes.append("All three tests are widely accepted for Canadian study permits")
    elif country == "australia":
        recommendations = ["TOEFL iBT", "IELTS", "PTE"]
        notes.append("TOEFL is now accepted for Australian visas (2024 update)")
        notes.append("All tests are recognized by Australian universities and immigration")
    elif country == "usa":
        recommendations = ["TOEFL iBT", "IELTS", "Duolingo"]
        notes.append("TOEFL iBT is the preferred test for US universities")
        notes.append("Most US institutions accept all three tests")
    elif "europe" in country or country in ["germany", "france", "netherlands", "italy", "spain"]:
        recommendations = ["TOEFL iBT", "IELTS", "Duolingo"]
        notes.append("TOEFL has wide acceptance across European universities")
        notes.append("Check specific university requirements as preferences may vary")
    else:
        recommendations = ["TOEFL iBT", "IELTS"]
        notes.append("TOEFL is globally accepted by over 11,500 institutions")
        notes.append("IELTS is also widely recognized internationally")
    
    # Apply filters based on urgency
    if urgency == "<1 week" and "IELTS" in [r for r in recommendations if "IELTS" in r and "UKVI" not in r]:
        # Remove regular IELTS for urgent needs (paper version takes longer)
        recommendations = [r for r in recommendations if not (r == "IELTS")]
        notes.append("IELTS paper-based test excluded due to urgent timeline")
    
    # Apply mode preferences
    if mode == "computer":
        if "IELTS" in recommendations:
            recommendations = [r if r != "IELTS" else "IELTS Computer-Based" for r in recommendations]
        notes.append("Computer-based test options prioritized based on your preference")
    elif mode == "paper":
        if "IELTS Computer-Based" in recommendations:
            recommendations = [r if r != "IELTS Computer-Based" else "IELTS Paper-Based" for r in recommendations]
        notes.append("Paper-based test options included based on your preference")
    
    # Add ETS partner discount note if TOEFL is recommended
    toefl_discount = False
    if any("TOEFL" in test for test in recommendations):
        notes.append("🎉 As an official ETS partner, we can offer significant discounts on TOEFL test fees. Use our agent code: GALVANIZE2025")
        toefl_discount = True
    
    # Add global acceptance note for TOEFL
    if any("TOEFL" in test for test in recommendations):
        notes.append("💡 Myth Buster: TOEFL isn't just for the US! It's accepted globally by universities worldwide")
    
    return {
        "recommended_tests": recommendations,
        "notes": notes,
        "has_toefl_discount": toefl_discount,
        "primary_recommendation": recommendations[0] if recommendations else "TOEFL iBT"
    }

@app.get("/")
async def root():
    """Redirect to quiz interface"""
    return {"message": "English Test Recommendation Quiz API", "frontend": "/static/index.html"}

@app.post("/api/submit-quiz")
async def submit_quiz(responses: QuizResponse):
    """Process quiz responses and generate recommendations"""
    try:
        # Convert to dict for processing
        response_dict = responses.dict(exclude_none=True)
        
        # Generate recommendations
        recommendations = get_test_recommendations(response_dict)
        
        # Store lead information if name and email provided
        if responses.name and responses.email:
            lead = UserLead(
                name=responses.name,
                email=responses.email,
                phone=responses.phone,
                quiz_responses=response_dict
            )
            quiz_responses.append(lead.dict())
            
            # Log lead capture (simulate CRM integration)
            logger.info(f"New lead captured: {responses.name} ({responses.email})")
            logger.info(f"Quiz responses: {response_dict}")
        
        return {
            "success": True,
            "recommendations": recommendations,
            "user_responses": response_dict
        }
        
    except Exception as e:
        logger.error(f"Error processing quiz: {str(e)}")
        raise HTTPException(status_code=500, detail="Error processing quiz responses")

@app.get("/api/leads")
async def get_leads():
    """Get all captured leads (for admin purposes)"""
    return {"leads": quiz_responses, "total": len(quiz_responses)}

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Quiz API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)