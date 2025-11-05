from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, Dict, Any, List
import logging
import json
import sys
import re
import uuid
from pathlib import Path
from datetime import datetime, timedelta

# Add parent directory to path to import from quiz_application root
sys.path.insert(0, str(Path(__file__).parent.parent))

from database import get_db_manager
from backend.recommendation_engine import RecommendationEngine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="TestSelector Quiz API",
    version="2.0.0",
    description="JSON-only API for English Test Recommendation Quiz"
)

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

# In-memory session storage (use Redis in production)
sessions = {}
SESSION_TIMEOUT = timedelta(hours=2)

# ==================== Data Structures ====================

# Comprehensive country list
COUNTRIES = [
    {"code": "us", "name": "United States"},
    {"code": "uk", "name": "United Kingdom"},
    {"code": "ca", "name": "Canada"},
    {"code": "au", "name": "Australia"},
    {"code": "nz", "name": "New Zealand"},
    {"code": "ie", "name": "Ireland"},
    {"code": "de", "name": "Germany"},
    {"code": "fr", "name": "France"},
    {"code": "es", "name": "Spain"},
    {"code": "it", "name": "Italy"},
    {"code": "nl", "name": "Netherlands"},
    {"code": "se", "name": "Sweden"},
    {"code": "no", "name": "Norway"},
    {"code": "dk", "name": "Denmark"},
    {"code": "fi", "name": "Finland"},
    {"code": "sg", "name": "Singapore"},
    {"code": "hk", "name": "Hong Kong"},
    {"code": "jp", "name": "Japan"},
    {"code": "kr", "name": "South Korea"},
    {"code": "cn", "name": "China"},
    {"code": "in", "name": "India"},
    {"code": "ae", "name": "United Arab Emirates"},
    {"code": "sa", "name": "Saudi Arabia"},
    {"code": "za", "name": "South Africa"},
    {"code": "br", "name": "Brazil"},
    {"code": "mx", "name": "Mexico"},
    {"code": "ar", "name": "Argentina"},
    {"code": "cl", "name": "Chile"},
    {"code": "my", "name": "Malaysia"},
    {"code": "th", "name": "Thailand"},
    {"code": "ph", "name": "Philippines"},
    {"code": "id", "name": "Indonesia"},
    {"code": "vn", "name": "Vietnam"},
    {"code": "pk", "name": "Pakistan"},
    {"code": "bd", "name": "Bangladesh"},
    {"code": "lk", "name": "Sri Lanka"},
    {"code": "np", "name": "Nepal"},
    {"code": "eg", "name": "Egypt"},
    {"code": "ng", "name": "Nigeria"},
    {"code": "ke", "name": "Kenya"},
    {"code": "gh", "name": "Ghana"},
    {"code": "tr", "name": "Turkey"},
    {"code": "il", "name": "Israel"},
    {"code": "pl", "name": "Poland"},
    {"code": "ru", "name": "Russia"},
    {"code": "cz", "name": "Czech Republic"},
    {"code": "at", "name": "Austria"},
    {"code": "ch", "name": "Switzerland"},
    {"code": "be", "name": "Belgium"},
    {"code": "pt", "name": "Portugal"},
    {"code": "gr", "name": "Greece"},
]

# Top cities per country
CITIES_BY_COUNTRY = {
    "us": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"],
    "uk": ["London", "Birmingham", "Manchester", "Leeds", "Glasgow", "Liverpool", "Newcastle", "Sheffield", "Bristol", "Edinburgh"],
    "ca": ["Toronto", "Montreal", "Vancouver", "Calgary", "Edmonton", "Ottawa", "Winnipeg", "Quebec City", "Hamilton", "Kitchener"],
    "au": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Gold Coast", "Canberra", "Newcastle", "Wollongong", "Hobart"],
    "nz": ["Auckland", "Wellington", "Christchurch", "Hamilton", "Tauranga", "Napier", "Dunedin", "Palmerston North", "Nelson", "Rotorua"],
    "ie": ["Dublin", "Cork", "Limerick", "Galway", "Waterford", "Drogheda", "Dundalk", "Swords", "Bray", "Navan"],
    "de": ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt", "Stuttgart", "Düsseldorf", "Dortmund", "Essen", "Leipzig"],
    "fr": ["Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille"],
    "sg": ["Singapore"],
    "hk": ["Hong Kong"],
    "in": ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Surat"],
    "ae": ["Dubai", "Abu Dhabi", "Sharjah", "Ajman", "Ras Al Khaimah", "Fujairah", "Al Ain"],
    "cn": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen", "Chengdu", "Hangzhou", "Wuhan", "Xi'an", "Nanjing", "Tianjin"],
    "jp": ["Tokyo", "Osaka", "Kyoto", "Yokohama", "Nagoya", "Sapporo", "Fukuoka", "Kobe", "Sendai", "Hiroshima"],
    "kr": ["Seoul", "Busan", "Incheon", "Daegu", "Daejeon", "Gwangju", "Ulsan", "Suwon"],
    "my": ["Kuala Lumpur", "George Town", "Ipoh", "Shah Alam", "Petaling Jaya", "Johor Bahru", "Malacca City"],
    "th": ["Bangkok", "Chiang Mai", "Phuket", "Pattaya", "Khon Kaen", "Nakhon Ratchasima", "Hat Yai"],
    "ph": ["Manila", "Quezon City", "Davao City", "Cebu City", "Makati", "Pasig", "Taguig", "Parañaque"],
    "id": ["Jakarta", "Surabaya", "Bandung", "Medan", "Bekasi", "Semarang", "Tangerang", "Depok"],
    "vn": ["Hanoi", "Ho Chi Minh City", "Da Nang", "Haiphong", "Can Tho", "Bien Hoa", "Nha Trang"],
    "pk": ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta"],
    "bd": ["Dhaka", "Chittagong", "Khulna", "Rajshahi", "Sylhet", "Barisal", "Rangpur", "Mymensingh"],
    "lk": ["Colombo", "Kandy", "Galle", "Jaffna", "Negombo", "Trincomalee", "Batticaloa"],
    "np": ["Kathmandu", "Pokhara", "Lalitpur", "Bharatpur", "Biratnagar", "Birgunj", "Dharan"],
    "za": ["Johannesburg", "Cape Town", "Durban", "Pretoria", "Port Elizabeth", "Bloemfontein", "East London"],
    "ng": ["Lagos", "Abuja", "Kano", "Ibadan", "Port Harcourt", "Benin City", "Kaduna", "Enugu"],
    "mx": ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Tijuana", "León", "Ciudad Juárez"],
    "br": ["São Paulo", "Rio de Janeiro", "Brasília", "Salvador", "Fortaleza", "Belo Horizonte", "Manaus"],
}

# Budget ranges in Indian Rupees
BUDGET_RANGES = [
    {"value": "below_5000", "label": "Below ₹5,000", "min": 0, "max": 5000},
    {"value": "5000_10000", "label": "₹5,000 - ₹10,000", "min": 5000, "max": 10000},
    {"value": "10000_15000", "label": "₹10,000 - ₹15,000", "min": 10000, "max": 15000},
    {"value": "15000_20000", "label": "₹15,000 - ₹20,000", "min": 15000, "max": 20000},
    {"value": "above_20000", "label": "Above ₹20,000", "min": 20000, "max": 999999},
    {"value": "no_preference", "label": "No preference", "min": 0, "max": 999999}
]

# ==================== Pydantic Models ====================

class QuizResponse(BaseModel):
    """Legacy quiz response model (kept for backward compatibility)"""
    # Common fields for all personas
    persona_type: Optional[str] = "student"
    timeline: Optional[str] = None
    test_urgency: Optional[str] = None
    test_mode: Optional[str] = None
    test_location_preference: Optional[str] = None
    test_location: Optional[str] = None
    test_experience: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    budget: Optional[str] = None
    current_country: Optional[str] = None
    current_city: Optional[str] = None

    # Student-specific fields
    countries: Optional[List[str]] = None
    country: Optional[str] = None
    knows_universities: Optional[bool] = None
    target_universities: Optional[str] = None
    target_universities_data: Optional[List[Dict[str, Any]]] = None
    target_country: Optional[str] = None


# ==================== New API Models ====================

class StartQuizRequest(BaseModel):
    """Request to start a new quiz session"""
    persona_type: Optional[str] = "student"


class StartQuizResponse(BaseModel):
    """Response when starting a quiz"""
    session_id: str
    question: Dict[str, Any]


class QuestionRequest(BaseModel):
    """Request to submit an answer and get next question"""
    session_id: str
    question_id: str
    answer: Any


class QuestionResponse(BaseModel):
    """Response with next question or completion status"""
    complete: bool
    question: Optional[Dict[str, Any]] = None
    message: Optional[str] = None


class CaptureLeadRequest(BaseModel):
    """Request to capture user contact information"""
    session_id: str
    name: str
    email: EmailStr
    phone: Optional[str] = None

    @field_validator('phone')
    @classmethod
    def validate_phone_e164(cls, v):
        """Validate phone number in E.164 format"""
        if v is None or v.strip() == '':
            return None

        # E.164 format: +[country code][number] (max 15 digits)
        e164_pattern = r'^\+[1-9]\d{1,14}$'

        if not re.match(e164_pattern, v):
            raise ValueError(
                'Phone number must be in E.164 format (e.g., +12025551234). '
                'Start with + followed by country code and number (max 15 digits total).'
            )
        return v


class CaptureLeadResponse(BaseModel):
    """Response after capturing lead"""
    success: bool
    message: str
    user_id: Optional[int] = None


class ResultsRequest(BaseModel):
    """Request to get quiz results"""
    session_id: str


class ResultsResponse(BaseModel):
    """Response with quiz results and recommendations"""
    success: bool
    recommendations: Dict[str, Any]
    user_responses: Dict[str, Any]

# ==================== Session Management ====================

def create_session(persona_type: str = "student") -> str:
    """Create a new quiz session"""
    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "responses": {"persona_type": persona_type},
        "created_at": datetime.utcnow(),
        "expires_at": datetime.utcnow() + SESSION_TIMEOUT,
        "current_question": "q0"
    }
    logger.info(f"Created new session: {session_id}")
    return session_id


def get_session(session_id: str) -> Optional[Dict]:
    """Retrieve session data"""
    session = sessions.get(session_id)
    if not session:
        return None
    if datetime.utcnow() > session["expires_at"]:
        del sessions[session_id]
        return None
    return session


def update_session(session_id: str, question_id: str, answer: Any):
    """Update session with new response"""
    session = get_session(session_id)
    if session:
        session["responses"][question_id] = answer
        session["current_question"] = question_id
        session["expires_at"] = datetime.utcnow() + SESSION_TIMEOUT


def cleanup_expired_sessions():
    """Remove expired sessions"""
    current_time = datetime.utcnow()
    expired = [sid for sid, session in sessions.items() if current_time > session["expires_at"]]
    for sid in expired:
        del sessions[sid]
    if expired:
        logger.info(f"Cleaned up {len(expired)} expired sessions")


# ==================== Question Configuration ====================

def get_question_config(question_id: str) -> Optional[Dict[str, Any]]:
    """
    Return question configuration for the new 12-question student flow:
    q0: Purpose (Student/Immigrant/Professional) - ONLY STUDENT FOR NOW
    q1: Target country (single selection)
    q2: Universities in mind? (Yes/No)
    q3: Which universities? (conditional)
    q4: Current country location
    q5: Current city location
    q6: Budget (optional)
    q7: Results timeline
    q8: Test format
    q9: Test location
    q10: Test history
    q11: Contact info
    """

    questions = {
        "q0": {
            "id": "q0",
            "step": 1,
            "question": "What is your purpose?",
            "type": "single_choice",
            "options": [
                {"value": "student", "label": "Student", "icon": "🎓"},
                {"value": "immigrant", "label": "Immigrant", "icon": "🏠", "disabled": True},
                {"value": "professional", "label": "Working Professional", "icon": "👔", "disabled": True}
            ],
            "note": "Currently only Student flow is available",
            "next_question": "q1"
        },

        "q1": {
            "id": "q1",
            "step": 2,
            "question": "Which country are you looking for?",
            "type": "dropdown",
            "options": COUNTRIES,
            "next_question": "q2"
        },

        "q2": {
            "id": "q2",
            "step": 3,
            "question": "Do you have any universities in mind?",
            "type": "single_choice",
            "options": [
                {"value": "yes", "label": "Yes"},
                {"value": "no", "label": "No"}
            ],
            "next_question": "conditional"  # q3 if yes, q4 if no
        },

        "q3": {
            "id": "q3",
            "step": 4,
            "question": "Which universities?",
            "sub_question": "Search and select your target universities (filtered by selected country)",
            "type": "university_search",
            "placeholder": "Start typing to search universities...",
            "next_question": "q4"
        },

        "q4": {
            "id": "q4",
            "step": 5,
            "question": "Which country are you currently located in?",
            "type": "dropdown",
            "options": COUNTRIES,
            "next_question": "q5"
        },

        "q5": {
            "id": "q5",
            "step": 6,
            "question": "Which city are you located in?",
            "sub_question": "Select from top cities in your country",
            "type": "dropdown",
            "options": [],  # Will be populated dynamically based on q4
            "dynamic": True,
            "depends_on": "q4",
            "next_question": "q6"
        },

        "q6": {
            "id": "q6",
            "step": 7,
            "question": "What is your budget?",
            "sub_question": "(optional)",
            "type": "dropdown",
            "options": BUDGET_RANGES,
            "optional": True,
            "next_question": "q7"
        },

        "q7": {
            "id": "q7",
            "step": 8,
            "question": "How soon do you need your results?",
            "type": "dropdown",
            "options": [
                {"value": "within_2_days", "label": "Within 2 days (urgent)"},
                {"value": "within_1_week", "label": "Within 1 week"},
                {"value": "within_2_weeks", "label": "Within 2 weeks"},
                {"value": "within_1_month", "label": "Within 1 month"},
                {"value": "more_than_1_month", "label": "More than 1 month"}
            ],
            "next_question": "q8"
        },

        "q8": {
            "id": "q8",
            "step": 9,
            "question": "What is your preferred test format?",
            "type": "single_choice",
            "options": [
                {"value": "cbt", "label": "CBT (Computer Based Test)"},
                {"value": "pbt", "label": "PBT (Paper Based Test)"},
                {"value": "either", "label": "Either"}
            ],
            "next_question": "q9"
        },

        "q9": {
            "id": "q9",
            "step": 10,
            "question": "Where would you prefer to take your test?",
            "type": "single_choice",
            "options": [
                {"value": "home", "label": "Home (Online)"},
                {"value": "test_center", "label": "Test Center"},
                {"value": "either", "label": "Either"}
            ],
            "next_question": "q10"
        },

        "q10": {
            "id": "q10",
            "step": 11,
            "question": "Have you appeared for any English proficiency test before?",
            "type": "single_choice",
            "options": [
                {"value": "toefl", "label": "TOEFL"},
                {"value": "ielts", "label": "IELTS"},
                {"value": "pte", "label": "PTE"},
                {"value": "duolingo", "label": "Duolingo"},
                {"value": "no", "label": "No"},
                {"value": "other", "label": "Other"}
            ],
            "next_question": "complete"
        }
    }

    question = questions.get(question_id)

    # Handle dynamic city options based on current country
    if question and question_id == "q5":
        # This will be populated dynamically in get_next_question
        return question

    return question


def get_next_question_id(current_question_id: str, answer: Any, responses: Dict) -> Optional[str]:
    """
    Determine the next question ID based on current question and answer

    Args:
        current_question_id: Current question ID
        answer: User's answer to current question
        responses: All user responses so far

    Returns:
        Next question ID or None if quiz is complete
    """

    # q2 conditional: If user has universities in mind, go to q3, else skip to q4
    if current_question_id == "q2":
        return "q3" if answer == "yes" else "q4"

    # Default: Get next_question from config
    config = get_question_config(current_question_id)
    if config:
        next_q = config.get("next_question")
        if next_q and next_q not in ["conditional", "complete"]:
            return next_q
        if next_q == "complete":
            return None

    return None


def get_dynamic_question(question_id: str, responses: Dict) -> Optional[Dict[str, Any]]:
    """
    Get question with dynamically populated options

    Args:
        question_id: Question ID
        responses: Current user responses

    Returns:
        Question config with dynamic options
    """

    question = get_question_config(question_id)
    if not question:
        return None

    # q5: Populate cities based on selected current country (q4)
    if question_id == "q5" and "q4" in responses:
        current_country_code = responses["q4"]
        cities = CITIES_BY_COUNTRY.get(current_country_code, ["Other"])
        question["options"] = [{"value": city.lower().replace(" ", "_"), "label": city} for city in cities]

    return question


# ==================== Helper Functions ====================

def create_fallback_recommendations(countries: List[str]) -> Dict[str, Any]:
    """Generate basic fallback recommendations when advanced engine fails"""
    country_list = countries if isinstance(countries, list) else [countries]

    if "uk" in country_list:
        tests = ["IELTS UKVI", "IELTS", "TOEFL"]
    elif "us" in country_list or "usa" in country_list:
        tests = ["TOEFL", "IELTS", "PTE"]
    elif any(c in country_list for c in ["ca", "canada", "au", "australia"]):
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
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, TRUE)
        """
        
        countries_json = json.dumps(response_dict.get('countries', []))
        universities_data = response_dict.get('target_universities', [])
        universities_json = json.dumps(universities_data) if universities_data else json.dumps([])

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
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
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
        VALUES (%s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
        """

        rec_params = (
            user_id,
            json.dumps(recommendations.get('recommended_tests', [])),
            recommendations.get('reasoning', ''),
            recommendations.get('confidence_score', 0.7),
            json.dumps(response_dict.get('country', response_dict.get('countries', []))),
            json.dumps(response_dict)
        )

        db_manager.execute_insert(rec_query, rec_params)
        logger.info("Recommendation stored in database")

    except Exception as e:
        logger.warning(f"Failed to store recommendation: {e}")


def store_user_data_session(session_id: str, name: str, email: str, phone: Optional[str]) -> Optional[int]:
    """Store user data from session in database and return user ID"""
    session = get_session(session_id)
    if not session:
        return None

    responses = session["responses"]

    try:
        user_query = """
        INSERT INTO users (email, name, phone, target_countries, target_universities,
                         test_location, test_location_preference, test_urgency, test_format_preference,
                         quiz_completed_at, is_lead)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP, TRUE)
        """

        # Extract relevant data from responses
        target_country = responses.get('q1', '')
        universities = responses.get('q3', '')
        current_city = responses.get('q5', '')
        budget = responses.get('q6', '')
        timeline = responses.get('q7', '')
        test_format = responses.get('q8', '')
        test_location = responses.get('q9', '')

        user_params = (
            email,
            name,
            phone,
            json.dumps([target_country]) if target_country else json.dumps([]),
            json.dumps(universities) if universities else json.dumps([]),
            current_city,
            test_location,
            timeline,
            test_format,
        )

        user_id = db_manager.execute_insert(user_query, user_params)
        logger.info(f"User stored in database with ID: {user_id}")

        # Store detailed quiz responses
        response_query = """
        INSERT INTO quiz_responses (user_id, countries, knows_universities, target_universities,
                                  test_urgency, test_format_preference, test_location,
                                  test_location_preference, raw_responses, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
        """

        response_params = (
            user_id,
            json.dumps([target_country]) if target_country else json.dumps([]),
            responses.get('q2') == 'yes',
            json.dumps(universities) if universities else json.dumps([]),
            timeline,
            test_format,
            current_city,
            test_location,
            json.dumps(responses)
        )

        db_manager.execute_insert(response_query, response_params)

        # Store in session for results generation
        session["user_id"] = user_id
        session["user_name"] = name
        session["user_email"] = email

        return user_id

    except Exception as e:
        logger.warning(f"Database storage failed: {e}")
        return None

# ==================== New API v2 Endpoints ====================

@app.post("/api/v1/quiz/start", response_model=StartQuizResponse)
async def start_quiz(request: StartQuizRequest):
    """
    Start a new quiz session

    Returns:
        - session_id: Unique session identifier
        - question: First question configuration (q0 - purpose selection)
    """
    try:
        # Create new session
        session_id = create_session(request.persona_type)

        # Get first question
        first_question = get_question_config("q0")

        if not first_question:
            raise HTTPException(status_code=500, detail="Failed to load first question")

        return StartQuizResponse(
            session_id=session_id,
            question=first_question
        )

    except Exception as e:
        logger.error(f"Error starting quiz: {e}")
        raise HTTPException(status_code=500, detail="Failed to start quiz")


@app.post("/api/v1/quiz/question", response_model=QuestionResponse)
async def submit_answer(request: QuestionRequest):
    """
    Submit an answer and get the next question

    Args:
        - session_id: Session identifier
        - question_id: Current question ID
        - answer: User's answer

    Returns:
        - complete: Boolean indicating if quiz is complete
        - question: Next question configuration (if not complete)
    """
    try:
        # Validate session
        session = get_session(request.session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found or expired")

        # Store answer
        update_session(request.session_id, request.question_id, request.answer)

        # Determine next question
        next_question_id = get_next_question_id(
            request.question_id,
            request.answer,
            session["responses"]
        )

        # Check if quiz is complete
        if next_question_id is None or next_question_id == "complete":
            return QuestionResponse(
                complete=True,
                message="Quiz completed. Please capture lead and get results."
            )

        # Get next question configuration (with dynamic options if needed)
        next_question = get_dynamic_question(next_question_id, session["responses"])

        if not next_question:
            raise HTTPException(status_code=500, detail="Failed to load next question")

        return QuestionResponse(
            complete=False,
            question=next_question
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing question: {e}")
        raise HTTPException(status_code=500, detail="Failed to process question")


@app.post("/api/v1/quiz/capture-lead", response_model=CaptureLeadResponse)
async def capture_lead(request: CaptureLeadRequest):
    """
    Capture user contact information with E.164 phone validation

    Args:
        - session_id: Session identifier
        - name: User's full name
        - email: User's email address
        - phone: User's phone number in E.164 format (optional)

    Returns:
        - success: Boolean indicating success
        - message: Status message
        - user_id: Database user ID (if stored)
    """
    try:
        # Validate session
        session = get_session(request.session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found or expired")

        # Store user data in database
        user_id = store_user_data_session(
            request.session_id,
            request.name,
            request.email,
            request.phone
        )

        return CaptureLeadResponse(
            success=True,
            message="Contact information captured successfully",
            user_id=user_id
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error capturing lead: {e}")
        raise HTTPException(status_code=500, detail="Failed to capture lead")


@app.post("/api/v1/quiz/results", response_model=ResultsResponse)
async def get_results(request: ResultsRequest):
    """
    Get quiz results and recommendations

    Args:
        - session_id: Session identifier

    Returns:
        - success: Boolean indicating success
        - recommendations: Test recommendations with detailed analysis
        - user_responses: User's quiz responses
    """
    try:
        # Validate session
        session = get_session(request.session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found or expired")

        responses = session["responses"]

        # Ensure user has been captured
        if "user_id" not in session:
            raise HTTPException(
                status_code=400,
                detail="Please capture lead information before requesting results"
            )

        # Generate recommendations using advanced engine
        try:
            recommendations = recommendation_engine.generate_recommendations(responses)
            logger.info("Advanced recommendations generated successfully")
        except Exception as rec_error:
            logger.error(f"Advanced recommendation engine failed: {rec_error}")
            # Fallback recommendations
            target_country = responses.get('q1', 'us')
            recommendations = create_fallback_recommendations([target_country])
            logger.info("Using fallback recommendations")

        # Store recommendation in database
        user_id = session.get("user_id")
        if user_id:
            store_recommendation(user_id, recommendations, responses)

        return ResultsResponse(
            success=True,
            recommendations=recommendations,
            user_responses=responses
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating results: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate results")


# ==================== Legacy & Utility Endpoints ====================

@app.get("/")
async def root():
    """API information"""
    return {
        "name": "TestSelector Quiz API",
        "version": "2.0.0",
        "description": "JSON-only API for English Test Recommendation Quiz",
        "endpoints": {
            "start": "/api/v1/quiz/start",
            "question": "/api/v1/quiz/question",
            "capture_lead": "/api/v1/quiz/capture-lead",
            "results": "/api/v1/quiz/results",
            "health": "/api/health"
        },
        "legacy": {
            "submit_quiz": "/api/submit-quiz (deprecated)"
        }
    }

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
    cleanup_expired_sessions()  # Clean up on health checks
    return {
        "status": "healthy",
        "version": "2.0.0",
        "message": "Quiz API is running",
        "active_sessions": len(sessions),
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)