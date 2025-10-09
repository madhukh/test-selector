from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import logging
import json
import sys
from pathlib import Path

# Add parent directory to path to import from quiz_application root
sys.path.insert(0, str(Path(__file__).parent.parent))

from database import get_db_manager
from backend.recommendation_engine import RecommendationEngine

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

# Mount static files (using paths relative to backend directory)
BACKEND_DIR = Path(__file__).parent
QUIZ_APP_DIR = BACKEND_DIR.parent
app.mount("/static", StaticFiles(directory=str(QUIZ_APP_DIR / "static")), name="static")
app.mount("/data", StaticFiles(directory=str(QUIZ_APP_DIR / "data")), name="data")

# Initialize database and recommendation engine
db_manager = get_db_manager()
recommendation_engine = RecommendationEngine()

# Pydantic models
class QuizResponse(BaseModel):
    # Common fields for all personas
    persona_type: Optional[str] = "student"  # Default to student for backward compatibility
    timeline: Optional[str] = None  # Renamed from test_urgency for consistency
    test_urgency: Optional[str] = None  # Keep for backward compatibility
    test_mode: Optional[str] = None
    test_location_preference: Optional[str] = None
    test_location: Optional[str] = None
    test_experience: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

    # Student-specific fields
    countries: Optional[List[str]] = None
    country: Optional[str] = None  # For backward compatibility
    knows_universities: Optional[bool] = None
    target_universities: Optional[str] = None
    target_universities_data: Optional[List[Dict[str, Any]]] = None

    # Immigrant-specific fields
    target_country: Optional[str] = None
    visa_type: Optional[str] = None
    current_country: Optional[str] = None

    # Professional-specific fields
    profession: Optional[str] = None
    target_state: Optional[str] = None
    licensing_body: Optional[str] = None
    education_country: Optional[str] = None

def create_fallback_recommendations(countries: List[str]) -> Dict[str, Any]:
    """Generate basic fallback recommendations when advanced engine fails"""
    if "uk" in countries:
        tests = ["IELTS UKVI", "IELTS", "TOEFL"]
    elif "usa" in countries:
        tests = ["TOEFL", "IELTS", "PTE"]
    elif any(c in countries for c in ["canada", "australia"]):
        tests = ["TOEFL", "IELTS", "PTE"]
    else:
        tests = ["TOEFL", "IELTS", "PTE"]
    
    return {
        "recommended_tests": tests[:3],
        "detailed_recommendations": [],
        "notes": ["Basic recommendations due to system limitations. Please contact support for detailed analysis."],
        "confidence_score": 0.6,
        "reasoning": "Fallback recommendations based on target countries."
    }

def store_user_data(responses: QuizResponse, response_dict: Dict[str, Any]) -> Optional[int]:
    """Store user data in database and return user ID"""
    if not (responses.name and responses.email):
        return None
        
    try:
        user_query = """
        INSERT INTO users (email, name, phone, target_countries, target_universities, 
                         test_location, test_location_preference, test_urgency, test_format_preference, 
                         quiz_completed_at, is_lead)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, TRUE)
        """
        
        countries_json = json.dumps(response_dict.get('countries', []))
        universities_json = response_dict.get('target_universities', '')
        
        user_params = (
            responses.email,
            responses.name,
            responses.phone,
            countries_json,
            universities_json,
            response_dict.get('test_location'),
            response_dict.get('test_location_preference'),
            response_dict.get('test_urgency'),
            response_dict.get('test_mode'),
        )
        
        user_id = db_manager.execute_insert(user_query, user_params)
        logger.info(f"User stored in database with ID: {user_id}")
        
        # Store detailed quiz responses
        response_query = """
        INSERT INTO quiz_responses (user_id, countries, knows_universities, target_universities,
                                  test_urgency, test_format_preference, test_location,
                                  test_location_preference, raw_responses, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        """
        
        response_params = (
            user_id,
            countries_json,
            response_dict.get('knows_universities'),
            universities_json,
            response_dict.get('test_urgency'),
            response_dict.get('test_mode'),
            response_dict.get('test_location'),
            response_dict.get('test_location_preference'),
            json.dumps(response_dict)
        )
        
        db_manager.execute_insert(response_query, response_params)
        return user_id
        
    except Exception as e:
        logger.warning(f"Database storage failed: {e}")
        return None

def store_recommendation(user_id: int, recommendations: Dict[str, Any], response_dict: Dict[str, Any]) -> None:
    """Store recommendation in database"""
    try:
        rec_query = """
        INSERT INTO recommendations (user_id, recommended_tests, reasoning, confidence_score,
                                   based_on_countries, based_on_preferences, created_at)
        VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
        """
        
        rec_params = (
            user_id,
            json.dumps(recommendations.get('recommended_tests', [])),
            recommendations.get('reasoning', ''),
            recommendations.get('confidence_score', 0.7),
            json.dumps(response_dict.get('countries', [])),
            json.dumps(response_dict)
        )
        
        db_manager.execute_insert(rec_query, rec_params)
        logger.info("Recommendation stored in database")
        
    except Exception as e:
        logger.warning(f"Failed to store recommendation: {e}")

@app.get("/")
async def root():
    """Redirect to quiz interface"""
    return {"message": "English Test Recommendation Quiz API", "frontend": "/static/index.html"}

@app.post("/api/submit-quiz")
async def submit_quiz(responses: QuizResponse):
    """Process quiz responses and generate recommendations using advanced engine"""
    try:
        response_dict = responses.dict(exclude_none=True)
        logger.info(f"Processing quiz submission: {response_dict}")
        
        # Store user data in database
        user_id = store_user_data(responses, response_dict)
        
        # Generate recommendations using advanced engine
        try:
            recommendations = recommendation_engine.generate_recommendations(response_dict)
            logger.info("Advanced recommendations generated successfully")
        except Exception as rec_error:
            logger.error(f"Advanced recommendation engine failed: {rec_error}")
            countries = response_dict.get('countries', ['usa'])
            recommendations = create_fallback_recommendations(countries)
            logger.info("Using fallback recommendations")
        
        # Store recommendation in database
        if user_id and recommendations:
            store_recommendation(user_id, recommendations, response_dict)
        
        return {
            "success": True,
            "recommendations": recommendations,
            "user_responses": response_dict
        }
        
    except Exception as e:
        logger.error(f"Critical error processing quiz: {str(e)}")
        # Final fallback
        countries = response_dict.get('countries', ['usa']) if 'response_dict' in locals() else ['usa']
        return {
            "success": True,
            "recommendations": create_fallback_recommendations(countries),
            "user_responses": response_dict if 'response_dict' in locals() else {},
            "warning": "System temporarily unavailable. Basic recommendations provided."
        }

@app.get("/api/leads")
async def get_leads():
    """Get all captured leads from database (for admin purposes)"""
    try:
        query = """
        SELECT u.*, COUNT(qr.id) as quiz_count
        FROM users u
        LEFT JOIN quiz_responses qr ON u.id = qr.user_id
        WHERE u.is_lead = TRUE
        GROUP BY u.id
        ORDER BY u.created_at DESC
        """
        
        leads = db_manager.execute_query(query)
        return {"leads": leads, "total": len(leads)}
        
    except Exception as e:
        logger.error(f"Error fetching leads: {e}")
        return {"leads": [], "total": 0, "error": "Database temporarily unavailable"}

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Quiz API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)