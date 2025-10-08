-- English Test Recommendation Quiz Database Schema
-- Comprehensive schema for advanced recommendation engine

-- ============================================================================
-- CORE ENTITIES
-- ============================================================================

-- English proficiency tests with comprehensive metadata
CREATE TABLE tests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    description TEXT,
    test_type VARCHAR(20) CHECK (test_type IN ('academic', 'general', 'both')) DEFAULT 'both',
    duration_minutes INTEGER,
    scoring_system VARCHAR(50),
    max_score INTEGER,
    validity_years INTEGER DEFAULT 2,
    cost_usd DECIMAL(6,2),
    
    -- Test characteristics
    difficulty_level INTEGER CHECK (difficulty_level BETWEEN 1 AND 5),
    popularity_score INTEGER CHECK (popularity_score BETWEEN 1 AND 100),
    global_acceptance_rate DECIMAL(5,2) CHECK (global_acceptance_rate BETWEEN 0 AND 100),
    
    -- Test features
    supports_home_testing BOOLEAN DEFAULT FALSE,
    supports_center_testing BOOLEAN DEFAULT TRUE,
    quick_results BOOLEAN DEFAULT FALSE, -- Results within 1 week
    multiple_attempts_allowed BOOLEAN DEFAULT TRUE,
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Countries with specific test requirements and preferences
CREATE TABLE countries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code VARCHAR(10) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    region VARCHAR(50),
    
    -- Immigration/Study requirements
    requires_english_test BOOLEAN DEFAULT TRUE,
    preferred_test_types TEXT, -- JSON array of preferred test names
    minimum_score_requirements TEXT, -- JSON object with test_name: min_score
    
    -- Characteristics
    accepts_home_testing BOOLEAN DEFAULT TRUE,
    processing_speed VARCHAR(20) CHECK (processing_speed IN ('fast', 'medium', 'slow')) DEFAULT 'medium',
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Universities with test preferences and requirements
CREATE TABLE universities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    country_code VARCHAR(10) NOT NULL,
    city VARCHAR(100),
    state_province VARCHAR(100),
    
    -- University characteristics  
    type VARCHAR(20) CHECK (type IN ('public', 'private', 'mixed')) DEFAULT 'public',
    ranking INTEGER,
    is_popular BOOLEAN DEFAULT FALSE,
    
    -- Test requirements
    accepted_tests TEXT, -- JSON array of test names
    minimum_scores TEXT, -- JSON object with test_name: min_score
    preferred_tests TEXT, -- JSON array of preferred test names (ranked)
    
    -- Metadata
    website_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    
    FOREIGN KEY (country_code) REFERENCES countries(code)
);

-- ============================================================================
-- TEST DETAILED INFORMATION
-- ============================================================================

-- Pros and cons for each test
CREATE TABLE test_pros_cons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    test_id INTEGER NOT NULL,
    type VARCHAR(10) CHECK (type IN ('pro', 'con')) NOT NULL,
    description TEXT NOT NULL,
    category VARCHAR(50), -- e.g., 'convenience', 'recognition', 'difficulty', 'cost'
    priority INTEGER DEFAULT 1, -- Higher priority items shown first
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (test_id) REFERENCES tests(id) ON DELETE CASCADE
);

-- Country-specific test information and requirements
CREATE TABLE country_test_info (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country_code VARCHAR(10) NOT NULL,
    test_id INTEGER NOT NULL,
    
    -- Country-specific characteristics
    acceptance_rate DECIMAL(5,2) CHECK (acceptance_rate BETWEEN 0 AND 100),
    processing_priority INTEGER CHECK (processing_priority BETWEEN 1 AND 5) DEFAULT 3,
    special_notes TEXT,
    
    -- Requirements
    minimum_score INTEGER,
    recommended_score INTEGER,
    is_preferred BOOLEAN DEFAULT FALSE,
    is_required BOOLEAN DEFAULT FALSE,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (country_code) REFERENCES countries(code),
    FOREIGN KEY (test_id) REFERENCES tests(id),
    UNIQUE(country_code, test_id)
);

-- ============================================================================
-- USER DATA & RESPONSES
-- ============================================================================

-- User profiles and lead information
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(200),
    phone VARCHAR(50),
    
    -- Quiz context
    target_countries TEXT, -- JSON array of country codes
    target_universities TEXT, -- JSON array of university names
    test_location VARCHAR(200),
    test_location_preference VARCHAR(20), -- 'home', 'center', 'either'
    
    -- Preferences from quiz
    test_urgency VARCHAR(50),
    test_format_preference VARCHAR(20), -- 'computer', 'paper', 'no_preference'
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    quiz_completed_at TIMESTAMP,
    is_lead BOOLEAN DEFAULT TRUE
);

-- Individual quiz responses for analytics and improvement
CREATE TABLE quiz_responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    session_id VARCHAR(100), -- For anonymous sessions
    
    -- Quiz answers (stored as JSON for flexibility)
    countries TEXT, -- JSON array
    knows_universities BOOLEAN,
    target_universities TEXT,
    test_urgency VARCHAR(50),
    test_format_preference VARCHAR(20),
    test_location VARCHAR(200),
    test_location_preference VARCHAR(20),
    
    -- Raw response data
    raw_responses TEXT, -- Complete JSON of all responses
    
    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45),
    user_agent TEXT,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Generated recommendations for users
CREATE TABLE recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    session_id VARCHAR(100),
    
    -- Recommendation details
    recommended_tests TEXT NOT NULL, -- JSON array of test objects with scores
    reasoning TEXT, -- Why these tests were recommended
    confidence_score DECIMAL(4,2) CHECK (confidence_score BETWEEN 0 AND 1),
    
    -- Context
    based_on_countries TEXT, -- JSON array
    based_on_universities TEXT, -- JSON array
    based_on_preferences TEXT, -- JSON object
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- ============================================================================
-- PARTNER INTEGRATIONS
-- ============================================================================

-- Partner organizations (like Galvanize Test Prep)
CREATE TABLE partners (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    type VARCHAR(50), -- 'test_prep', 'voucher_provider', 'educational_service'
    
    -- Contact information
    website_url VARCHAR(500),
    contact_email VARCHAR(255),
    
    -- Integration details
    api_endpoint VARCHAR(500),
    api_key_name VARCHAR(100),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Partner services and links for specific tests
CREATE TABLE partner_services (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    partner_id INTEGER NOT NULL,
    test_id INTEGER,
    
    -- Service details
    service_type VARCHAR(50), -- 'preparation_course', 'voucher_code', 'registration_assistance'
    service_name VARCHAR(200),
    description TEXT,
    
    -- Links and codes
    service_url VARCHAR(500),
    voucher_code VARCHAR(100),
    discount_percentage DECIMAL(5,2),
    
    -- Display information
    call_to_action VARCHAR(200), -- e.g., "Get 20% off TOEFL prep course"
    display_priority INTEGER DEFAULT 1,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    
    FOREIGN KEY (partner_id) REFERENCES partners(id),
    FOREIGN KEY (test_id) REFERENCES tests(id)
);

-- ============================================================================
-- ANALYTICS & OPTIMIZATION
-- ============================================================================

-- Track recommendation effectiveness
CREATE TABLE recommendation_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recommendation_id INTEGER NOT NULL,
    user_id INTEGER,
    
    -- Feedback
    was_helpful BOOLEAN,
    selected_test VARCHAR(50),
    feedback_text TEXT,
    rating INTEGER CHECK (rating BETWEEN 1 AND 5),
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (recommendation_id) REFERENCES recommendations(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- ============================================================================
-- INDEXES FOR PERFORMANCE
-- ============================================================================

-- Core entity indexes
CREATE INDEX idx_tests_active ON tests(is_active);
CREATE INDEX idx_tests_popularity ON tests(popularity_score DESC);
CREATE INDEX idx_countries_code ON countries(code);
CREATE INDEX idx_universities_country ON universities(country_code);
CREATE INDEX idx_universities_popular ON universities(is_popular);

-- User and response indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created ON users(created_at);
CREATE INDEX idx_quiz_responses_created ON quiz_responses(created_at);
CREATE INDEX idx_quiz_responses_user ON quiz_responses(user_id);

-- Recommendation indexes
CREATE INDEX idx_recommendations_user ON recommendations(user_id);
CREATE INDEX idx_recommendations_created ON recommendations(created_at);

-- Partner service indexes
CREATE INDEX idx_partner_services_test ON partner_services(test_id);
CREATE INDEX idx_partner_services_active ON partner_services(is_active);

-- ============================================================================
-- TRIGGERS FOR DATA CONSISTENCY
-- ============================================================================

-- Update timestamp triggers
CREATE TRIGGER update_tests_timestamp 
    AFTER UPDATE ON tests
    BEGIN
        UPDATE tests SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;

CREATE TRIGGER update_users_timestamp 
    AFTER UPDATE ON users
    BEGIN
        UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;