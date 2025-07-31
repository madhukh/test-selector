from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import logging
from database import get_db_manager
from recommendation_engine import RecommendationEngine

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

# Initialize database and recommendation engine
db_manager = get_db_manager()
recommendation_engine = RecommendationEngine()

# Pydantic models
class QuizResponse(BaseModel):
    countries: Optional[List[str]] = None  # Multi-select countries
    country: Optional[str] = None  # For backward compatibility
    knows_universities: Optional[bool] = None
    target_universities: Optional[str] = None
    target_universities_data: Optional[List[Dict[str, Any]]] = None  # Full university data
    test_urgency: Optional[str] = None
    test_mode: Optional[str] = None
    test_location_preference: Optional[str] = None  # 'home', 'center', 'either'
    test_location: Optional[str] = None  # City for center testing
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class UserLead(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    quiz_responses: Dict[str, Any]

# Legacy simple recommendation function (fallback)
def get_simple_recommendations(responses: Dict[str, Any]) -> Dict[str, Any]:
    """Simple fallback recommendation logic"""
    country = responses.get("country", "").lower()
    countries = responses.get("countries", [country] if country else [])
    
    if not countries:
        countries = ["usa"]  # Default fallback
    
    # Simple country-based logic
    if "uk" in countries:
        tests = ["IELTS UKVI", "IELTS", "TOEFL"]
    elif "usa" in countries:
        tests = ["TOEFL", "IELTS", "PTE"]
    elif "canada" in countries or "australia" in countries:
        tests = ["TOEFL", "IELTS", "PTE"]
    else:
        tests = ["TOEFL", "IELTS", "PTE"]
    
    return {
        "recommended_tests": tests[:3],
        "notes": ["Basic recommendations based on country preferences."],
        "has_toefl_discount": True,
        "primary_recommendation": tests[0]
    }

@app.get("/")
async def root():
    """Redirect to quiz interface"""
    return {"message": "English Test Recommendation Quiz API", "frontend": "/static/index.html"}

@app.post("/api/submit-quiz")
async def submit_quiz(responses: QuizResponse):
    """Process quiz responses and generate recommendations using advanced engine"""
    try:
        # Convert to dict for processing
        response_dict = responses.dict(exclude_none=True)
        
        logger.info(f"Processing quiz submission: {response_dict}")
        
        # Store user data in database if name and email provided
        user_id = None
        if responses.name and responses.email:
            try:
                # Insert user record
                user_query = """
                INSERT INTO users (email, name, phone, target_countries, target_universities, 
                                 test_location, test_location_preference, test_urgency, test_format_preference, 
                                 quiz_completed_at, is_lead)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, TRUE)
                """
                
                # Prepare data for database
                countries_json = str(response_dict.get('countries', [])).replace("'", '"') if response_dict.get('countries') else None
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
                    response_dict.get('target_universities', ''),
                    response_dict.get('test_urgency'),
                    response_dict.get('test_mode'),
                    response_dict.get('test_location'),
                    response_dict.get('test_location_preference'),
                    str(response_dict).replace("'", '"')
                )
                
                db_manager.execute_insert(response_query, response_params)
                
            except Exception as db_error:
                logger.warning(f"Database storage failed, continuing with recommendation: {db_error}")
        
        # Generate recommendations using advanced engine
        try:
            recommendations = recommendation_engine.generate_recommendations(response_dict)
            logger.info(f"Advanced recommendations generated successfully")
        except Exception as rec_error:
            logger.error(f"Advanced recommendation engine failed: {rec_error}")
            logger.info("Falling back to simple recommendations")
            recommendations = get_simple_recommendations(response_dict)
        
        # Store recommendation in database if user was created
        if user_id and recommendations:
            try:
                rec_query = """
                INSERT INTO recommendations (user_id, recommended_tests, reasoning, confidence_score,
                                           based_on_countries, based_on_preferences, created_at)
                VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
                """
                
                rec_params = (
                    user_id,
                    str(recommendations.get('recommended_tests', [])).replace("'", '"'),
                    recommendations.get('reasoning', ''),
                    recommendations.get('confidence_score', 0.7),
                    str(response_dict.get('countries', [])).replace("'", '"'),
                    str(response_dict).replace("'", '"')
                )
                
                db_manager.execute_insert(rec_query, rec_params)
                logger.info("Recommendation stored in database")
                
            except Exception as rec_db_error:
                logger.warning(f"Failed to store recommendation in database: {rec_db_error}")
        
        return {
            "success": True,
            "recommendations": recommendations,
            "user_responses": response_dict
        }
        
    except Exception as e:
        logger.error(f"Error processing quiz: {str(e)}")
        # Return fallback recommendations instead of failing completely
        try:
            fallback_recommendations = get_simple_recommendations(response_dict)
            return {
                "success": True,
                "recommendations": fallback_recommendations,
                "user_responses": response_dict,
                "warning": "Using simplified recommendations due to system limitations"
            }
        except:
            raise HTTPException(status_code=500, detail="Error processing quiz responses")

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
        # Fallback to empty response
        return {"leads": [], "total": 0, "error": "Database error"}

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Quiz API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)