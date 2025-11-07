-- TestSelector.com - PostgreSQL Database Schema
-- Comprehensive schema for advanced recommendation engine
-- Migrated from SQLite with enhancements for 35,269 institution records

-- ============================================================================
-- CORE ENTITIES
-- ============================================================================

-- English proficiency tests with comprehensive metadata
CREATE TABLE tests (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    description TEXT,
    test_type VARCHAR(20) CHECK (test_type IN ('academic', 'general', 'both')) DEFAULT 'both',
    duration_minutes INTEGER,
    scoring_system VARCHAR(50),
    max_score INTEGER,
    validity_years INTEGER DEFAULT 2,
    cost_usd NUMERIC(6,2),

    -- Test characteristics
    difficulty_level INTEGER CHECK (difficulty_level BETWEEN 1 AND 5),
    popularity_score INTEGER CHECK (popularity_score BETWEEN 1 AND 100),
    global_acceptance_rate NUMERIC(5,2) CHECK (global_acceptance_rate BETWEEN 0 AND 100),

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
    id SERIAL PRIMARY KEY,
    code VARCHAR(10) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    region VARCHAR(50),

    -- Immigration/Study requirements
    requires_english_test BOOLEAN DEFAULT TRUE,
    preferred_test_types JSONB, -- Array of preferred test names
    minimum_score_requirements JSONB, -- Object with test_name: min_score

    -- Characteristics
    accepts_home_testing BOOLEAN DEFAULT TRUE,
    processing_speed VARCHAR(20) CHECK (processing_speed IN ('fast', 'medium', 'slow')) DEFAULT 'medium',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Universities with test preferences and requirements (DEPRECATED - replaced by organizations)
-- Preserved for backward compatibility during migration
CREATE TABLE universities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    country_code VARCHAR(10) NOT NULL,
    city VARCHAR(100),
    state_province VARCHAR(100),

    -- University characteristics
    type VARCHAR(20) CHECK (type IN ('public', 'private', 'mixed')) DEFAULT 'public',
    ranking INTEGER,
    is_popular BOOLEAN DEFAULT FALSE,

    -- Test requirements
    accepted_tests JSONB, -- Array of test names
    minimum_scores JSONB, -- Object with test_name: min_score
    preferred_tests JSONB, -- Array of preferred test names (ranked)

    -- Metadata
    website_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,

    FOREIGN KEY (country_code) REFERENCES countries(code)
);

-- ============================================================================
-- NEW: UNIFIED ORGANIZATION DATA (FROM 35,269 SCRAPED RECORDS)
-- ============================================================================

-- Canonical organization database (merged from 4 test providers)
-- Populated via ETL pipeline with fuzzy matching deduplication
CREATE TABLE organizations (
    id SERIAL PRIMARY KEY,

    -- Core identification
    canonical_name VARCHAR(300) NOT NULL, -- Normalized organization name
    display_name VARCHAR(300) NOT NULL, -- Display-friendly name
    normalized_name VARCHAR(300) NOT NULL, -- Lowercase, stripped for matching

    -- Classification
    org_type VARCHAR(50) CHECK (org_type IN (
        'university', 'college', 'language_school', 'employer',
        'government', 'professional_body', 'other'
    )) DEFAULT 'university',

    -- Location data
    country_code VARCHAR(10) REFERENCES countries(code),
    city VARCHAR(100),
    state_province VARCHAR(100),
    location_text TEXT, -- Full location string from source

    -- Metadata
    website_url VARCHAR(500),
    ranking INTEGER, -- Global ranking if available
    is_popular BOOLEAN DEFAULT FALSE,

    -- Source tracking (for audit trail)
    source_datasets JSONB, -- Array of sources: ["toefl", "ielts", "pte", "duolingo"]
    source_ids JSONB, -- Object mapping source to original ID

    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,

    -- Ensure uniqueness based on normalized name and location
    UNIQUE(normalized_name, country_code, city)
);

-- Many-to-many bridge table: Organizations ↔ Tests
-- Core relationship for recommendation engine
CREATE TABLE org_test_acceptance (
    id SERIAL PRIMARY KEY,
    organization_id INTEGER NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    test_id INTEGER NOT NULL REFERENCES tests(id) ON DELETE CASCADE,

    -- Test-specific requirements
    minimum_score INTEGER, -- Minimum score required
    recommended_score INTEGER, -- Recommended competitive score
    score_notes TEXT, -- Additional notes about scoring

    -- Acceptance characteristics
    is_preferred BOOLEAN DEFAULT FALSE, -- Preferred test for this org
    acceptance_priority INTEGER DEFAULT 50, -- 1-100 scale for ranking

    -- Source tracking
    source_dataset VARCHAR(20), -- Which scraper provided this data
    first_seen_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_verified_at TIMESTAMP,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Prevent duplicate relationships
    UNIQUE(organization_id, test_id)
);

-- ============================================================================
-- NEW: TEST QUALITATIVE CRITERIA (FOR ML SCORING)
-- ============================================================================

-- Qualitative test properties for recommendation scoring
-- Enables ML-based matching beyond simple acceptance lists
CREATE TABLE test_criteria (
    id SERIAL PRIMARY KEY,
    test_id INTEGER NOT NULL REFERENCES tests(id) ON DELETE CASCADE,

    -- Difficulty and format
    difficulty_reading INTEGER CHECK (difficulty_reading BETWEEN 1 AND 5),
    difficulty_listening INTEGER CHECK (difficulty_listening BETWEEN 1 AND 5),
    difficulty_speaking INTEGER CHECK (difficulty_speaking BETWEEN 1 AND 5),
    difficulty_writing INTEGER CHECK (difficulty_writing BETWEEN 1 AND 5),

    -- Test experience factors
    test_duration_minutes INTEGER,
    speaking_mode VARCHAR(20) CHECK (speaking_mode IN ('human_examiner', 'ai_recorded', 'both')),
    registration_ease INTEGER CHECK (registration_ease BETWEEN 1 AND 5), -- 1=hard, 5=easy
    result_speed_days INTEGER, -- Days until results available

    -- Preparation requirements
    prep_time_recommended_weeks INTEGER,
    cost_effectiveness_score INTEGER CHECK (cost_effectiveness_score BETWEEN 1 AND 5),

    -- Acceptance patterns
    us_acceptance_rate NUMERIC(5,2),
    uk_acceptance_rate NUMERIC(5,2),
    canada_acceptance_rate NUMERIC(5,2),
    australia_acceptance_rate NUMERIC(5,2),
    europe_acceptance_rate NUMERIC(5,2),

    -- Metadata
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(test_id)
);

-- ============================================================================
-- NEW: VISA AND IMMIGRATION RULES
-- ============================================================================

-- Immigration eligibility by country and visa type
-- Enables immigration-specific recommendations
CREATE TABLE visa_rules (
    id SERIAL PRIMARY KEY,

    -- Country and visa type
    country_code VARCHAR(10) NOT NULL REFERENCES countries(code),
    visa_type VARCHAR(100) NOT NULL, -- e.g., 'Student F-1', 'Skilled Worker', 'Post-Study Work'
    visa_category VARCHAR(50), -- e.g., 'student', 'work', 'immigration'

    -- English test requirements
    requires_english_test BOOLEAN DEFAULT TRUE,
    accepted_tests JSONB, -- Array of test names
    minimum_scores JSONB, -- Object with test_name: {overall: X, sections: {...}}

    -- Special rules
    exemptions JSONB, -- Array of exemption criteria
    special_notes TEXT,

    -- Processing details
    processing_time_weeks INTEGER,
    application_cost_usd NUMERIC(8,2),

    -- Metadata
    effective_date DATE,
    last_verified_at TIMESTAMP,
    source_url VARCHAR(500), -- Official government source
    is_active BOOLEAN DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(country_code, visa_type)
);

-- ============================================================================
-- TEST DETAILED INFORMATION
-- ============================================================================

-- Pros and cons for each test
CREATE TABLE test_pros_cons (
    id SERIAL PRIMARY KEY,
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
    id SERIAL PRIMARY KEY,
    country_code VARCHAR(10) NOT NULL,
    test_id INTEGER NOT NULL,

    -- Country-specific characteristics
    acceptance_rate NUMERIC(5,2) CHECK (acceptance_rate BETWEEN 0 AND 100),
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
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(200),
    phone VARCHAR(50),

    -- Quiz context
    target_countries JSONB, -- Array of country codes
    target_universities JSONB, -- Array of university names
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

-- NEW: Extended user profiles for detailed quiz capture
-- Links to users table, stores comprehensive quiz responses
CREATE TABLE user_profiles (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    session_id VARCHAR(100) UNIQUE, -- For anonymous sessions before lead capture

    -- Persona and goals
    persona_type VARCHAR(20) CHECK (persona_type IN ('student', 'immigration', 'professional')),
    study_level VARCHAR(50), -- undergraduate, graduate, phd, language_program
    application_timeline VARCHAR(50), -- immediate, 3_months, 6_months, 1_year, exploring

    -- Destination preferences
    target_countries JSONB, -- Array of country codes with priority
    target_universities JSONB, -- Array of university names if known
    knows_universities BOOLEAN,

    -- Test preferences and constraints
    budget_range VARCHAR(50), -- under_100, 100_200, 200_300, flexible
    test_urgency VARCHAR(50), -- urgent_1_month, moderate_3_months, flexible_6_plus
    test_format_preference VARCHAR(20), -- computer, paper, no_preference
    test_location_preference VARCHAR(20), -- home, center, either
    current_location_country VARCHAR(10),
    current_location_city VARCHAR(100),

    -- Experience and history
    has_test_history BOOLEAN,
    previous_tests_taken JSONB, -- Array of {test_name, score, date}
    english_proficiency_self_assessment VARCHAR(20), -- beginner, intermediate, advanced, native

    -- Special considerations
    has_disability_accommodation BOOLEAN DEFAULT FALSE,
    accommodation_notes TEXT,

    -- Calculated fields (from recommendation engine)
    risk_tolerance_score INTEGER CHECK (risk_tolerance_score BETWEEN 1 AND 100),
    preparation_time_available_weeks INTEGER,

    -- Timestamps
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);

-- Individual quiz responses for analytics and improvement (DEPRECATED)
-- Preserved for backward compatibility, replaced by user_profiles
CREATE TABLE quiz_responses (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    session_id VARCHAR(100), -- For anonymous sessions

    -- Quiz answers (stored as JSON for flexibility)
    countries JSONB, -- Array
    knows_universities BOOLEAN,
    target_universities JSONB,
    test_urgency VARCHAR(50),
    test_format_preference VARCHAR(20),
    test_location VARCHAR(200),
    test_location_preference VARCHAR(20),

    -- Raw response data
    raw_responses JSONB, -- Complete JSON of all responses

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45),
    user_agent TEXT,

    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Generated recommendations for users
CREATE TABLE recommendations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    user_profile_id INTEGER REFERENCES user_profiles(id) ON DELETE SET NULL,
    session_id VARCHAR(100),

    -- Recommendation details
    recommended_tests JSONB NOT NULL, -- Array of test objects with scores and reasoning
    reasoning TEXT, -- Overall why these tests were recommended
    confidence_score NUMERIC(4,2) CHECK (confidence_score BETWEEN 0 AND 1),

    -- Ranking and scoring
    primary_recommendation INTEGER REFERENCES tests(id), -- Top recommended test
    recommendation_scores JSONB, -- Detailed scoring breakdown per test

    -- Context
    based_on_countries JSONB, -- Array
    based_on_universities JSONB, -- Array
    based_on_preferences JSONB, -- Object

    -- Algorithm metadata
    algorithm_version VARCHAR(20), -- Track which recommendation algorithm was used
    calculation_time_ms INTEGER, -- Performance tracking

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- ============================================================================
-- NEW: PARTNER INTEGRATIONS
-- ============================================================================

-- Partner organizations with commission structures
CREATE TABLE integration_partners (
    id SERIAL PRIMARY KEY,

    -- Partner identification
    partner_name VARCHAR(200) NOT NULL,
    partner_type VARCHAR(50) CHECK (partner_type IN (
        'test_prep', 'voucher_provider', 'university_consulting',
        'visa_consulting', 'test_registration'
    )),

    -- Contact and integration
    website_url VARCHAR(500),
    contact_email VARCHAR(255),
    api_endpoint VARCHAR(500),
    api_key_encrypted TEXT, -- Encrypted API key

    -- Business terms
    commission_structure VARCHAR(50), -- 'percentage', 'flat_fee', 'tiered'
    commission_rate NUMERIC(5,2), -- Percentage or flat fee
    commission_terms JSONB, -- Detailed commission tiers and rules

    -- Supported tests/services
    supported_tests JSONB, -- Array of test names this partner covers
    service_types JSONB, -- Array of service types offered

    -- Display and priority
    display_priority INTEGER DEFAULT 50, -- 1-100 for ordering
    is_featured BOOLEAN DEFAULT FALSE,

    -- Performance tracking
    total_referrals INTEGER DEFAULT 0,
    total_conversions INTEGER DEFAULT 0,
    conversion_rate NUMERIC(5,2),
    total_revenue_usd NUMERIC(12,2) DEFAULT 0,

    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    contract_start_date DATE,
    contract_end_date DATE,

    -- Metadata
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_api_sync TIMESTAMP
);

-- Partner services and offers
CREATE TABLE partner_services (
    id SERIAL PRIMARY KEY,
    partner_id INTEGER NOT NULL REFERENCES integration_partners(id) ON DELETE CASCADE,
    test_id INTEGER REFERENCES tests(id),

    -- Service details
    service_type VARCHAR(50), -- 'preparation_course', 'voucher_code', 'registration_assistance'
    service_name VARCHAR(200),
    description TEXT,

    -- Pricing
    regular_price_usd NUMERIC(8,2),
    discounted_price_usd NUMERIC(8,2),
    discount_percentage NUMERIC(5,2),

    -- Links and codes
    service_url VARCHAR(500),
    affiliate_code VARCHAR(100), -- Tracking code for attribution
    voucher_code VARCHAR(100),

    -- Display information
    call_to_action VARCHAR(200), -- e.g., "Get 20% off TOEFL prep course"
    display_priority INTEGER DEFAULT 1,
    thumbnail_url VARCHAR(500),

    -- Availability
    is_active BOOLEAN DEFAULT TRUE,
    valid_from DATE,
    valid_until DATE,
    max_redemptions INTEGER, -- Null = unlimited
    current_redemptions INTEGER DEFAULT 0,

    -- Performance
    click_count INTEGER DEFAULT 0,
    conversion_count INTEGER DEFAULT 0,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Legacy partners table (DEPRECATED - replaced by integration_partners)
-- Preserved for backward compatibility
CREATE TABLE partners (
    id SERIAL PRIMARY KEY,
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

-- ============================================================================
-- ANALYTICS & OPTIMIZATION
-- ============================================================================

-- Track recommendation effectiveness
CREATE TABLE recommendation_feedback (
    id SERIAL PRIMARY KEY,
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
CREATE INDEX idx_tests_name ON tests(name);

CREATE INDEX idx_countries_code ON countries(code);
CREATE INDEX idx_countries_active ON countries(is_active);

CREATE INDEX idx_universities_country ON universities(country_code);
CREATE INDEX idx_universities_popular ON universities(is_popular);

-- NEW: Organization indexes (critical for recommendation engine)
CREATE INDEX idx_orgs_canonical_name ON organizations(canonical_name);
CREATE INDEX idx_orgs_normalized_name ON organizations(normalized_name);
CREATE INDEX idx_orgs_country ON organizations(country_code);
CREATE INDEX idx_orgs_type ON organizations(org_type);
CREATE INDEX idx_orgs_active ON organizations(is_active);
CREATE INDEX idx_orgs_popular ON organizations(is_popular DESC);
CREATE INDEX idx_orgs_source_datasets ON organizations USING GIN(source_datasets);

-- NEW: Many-to-many relationship indexes
CREATE INDEX idx_org_test_org_id ON org_test_acceptance(organization_id);
CREATE INDEX idx_org_test_test_id ON org_test_acceptance(test_id);
CREATE INDEX idx_org_test_preferred ON org_test_acceptance(is_preferred);
CREATE INDEX idx_org_test_priority ON org_test_acceptance(acceptance_priority DESC);

-- NEW: Test criteria indexes
CREATE INDEX idx_test_criteria_test_id ON test_criteria(test_id);

-- NEW: Visa rules indexes
CREATE INDEX idx_visa_rules_country ON visa_rules(country_code);
CREATE INDEX idx_visa_rules_category ON visa_rules(visa_category);
CREATE INDEX idx_visa_rules_active ON visa_rules(is_active);

-- User and response indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created ON users(created_at);
CREATE INDEX idx_users_is_lead ON users(is_lead);

-- NEW: User profiles indexes
CREATE INDEX idx_user_profiles_user_id ON user_profiles(user_id);
CREATE INDEX idx_user_profiles_session_id ON user_profiles(session_id);
CREATE INDEX idx_user_profiles_persona ON user_profiles(persona_type);
CREATE INDEX idx_user_profiles_created ON user_profiles(created_at DESC);

CREATE INDEX idx_quiz_responses_created ON quiz_responses(created_at);
CREATE INDEX idx_quiz_responses_user ON quiz_responses(user_id);
CREATE INDEX idx_quiz_responses_session ON quiz_responses(session_id);

-- Recommendation indexes
CREATE INDEX idx_recommendations_user ON recommendations(user_id);
CREATE INDEX idx_recommendations_user_profile ON recommendations(user_profile_id);
CREATE INDEX idx_recommendations_session ON recommendations(session_id);
CREATE INDEX idx_recommendations_created ON recommendations(created_at DESC);
CREATE INDEX idx_recommendations_primary ON recommendations(primary_recommendation);

-- NEW: Partner indexes
CREATE INDEX idx_integration_partners_active ON integration_partners(is_active);
CREATE INDEX idx_integration_partners_type ON integration_partners(partner_type);
CREATE INDEX idx_integration_partners_priority ON integration_partners(display_priority DESC);
CREATE INDEX idx_integration_partners_featured ON integration_partners(is_featured);

CREATE INDEX idx_partner_services_partner_id ON partner_services(partner_id);
CREATE INDEX idx_partner_services_test ON partner_services(test_id);
CREATE INDEX idx_partner_services_active ON partner_services(is_active);
CREATE INDEX idx_partner_services_priority ON partner_services(display_priority DESC);

-- Analytics indexes
CREATE INDEX idx_recommendation_feedback_rec_id ON recommendation_feedback(recommendation_id);
CREATE INDEX idx_recommendation_feedback_user ON recommendation_feedback(user_id);

-- ============================================================================
-- TRIGGERS FOR DATA CONSISTENCY
-- ============================================================================

-- Function to update timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply timestamp triggers to all tables with updated_at
CREATE TRIGGER update_tests_timestamp
    BEFORE UPDATE ON tests
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_users_timestamp
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_organizations_timestamp
    BEFORE UPDATE ON organizations
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_profiles_timestamp
    BEFORE UPDATE ON user_profiles
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_org_test_acceptance_timestamp
    BEFORE UPDATE ON org_test_acceptance
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_visa_rules_timestamp
    BEFORE UPDATE ON visa_rules
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_integration_partners_timestamp
    BEFORE UPDATE ON integration_partners
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_partner_services_timestamp
    BEFORE UPDATE ON partner_services
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- ============================================================================
-- INITIAL DATA SEEDING
-- ============================================================================

-- Seed test data (TOEFL, IELTS, PTE variants, Duolingo)
INSERT INTO tests (name, full_name, description, test_type, duration_minutes, scoring_system, max_score, validity_years, cost_usd, difficulty_level, popularity_score, global_acceptance_rate, supports_home_testing, supports_center_testing, quick_results) VALUES
('TOEFL', 'Test of English as a Foreign Language', 'Academic English test widely accepted by universities in the USA and Canada', 'academic', 180, '0-120 scale', 120, 2, 195, 4, 90, 95, FALSE, TRUE, FALSE),
('IELTS', 'International English Language Testing System', 'British-based English test accepted globally, especially in UK and Australia', 'both', 165, '0-9 band score', 9, 2, 255, 4, 95, 98, FALSE, TRUE, FALSE),
('PTE', 'Pearson Test of English Academic', 'Computer-based English test for university admission, study, and immigration. Features AI-scored integrated tasks, continuous 2-hour session, and fast 48-hour results. Available at authorized centers and online.', 'academic', 120, '10-90 scale', 90, 2, 215, 3, 70, 85, TRUE, TRUE, TRUE),
('PTE UKVI', 'PTE Academic UKVI / PTE Core', 'UK visa & immigration approved variant of PTE Academic. Same structure as PTE Academic but taken at UKVI-approved centers with stricter proctoring standards. Required for UK visa applications.', 'both', 120, '10-90 scale', 90, 2, 215, 3, 75, 100, FALSE, TRUE, TRUE),
('PTE Home', 'PTE Home', 'Fully online English test for UK Home Office visa routes (family/work). Taken entirely from home under remote proctoring with strict environment rules. Tests listening, reading, and speaking skills.', 'general', 90, '10-90 scale', 90, 2, 183, 2, 50, 100, TRUE, FALSE, TRUE),
('Duolingo', 'Duolingo English Test', 'Fully online adaptive English test taken from home. 60-minute test with adaptive algorithm, AI proctoring, and 48-hour results. Includes adaptive test component and video interview/writing sample. No test centers - available 24/7 on-demand. Growing acceptance worldwide.', 'both', 60, '10-160 scale', 160, 2, 65, 2, 75, 80, TRUE, FALSE, TRUE);

-- Seed major countries
INSERT INTO countries (code, name, region, requires_english_test, accepts_home_testing, processing_speed) VALUES
('USA', 'United States', 'North America', TRUE, TRUE, 'medium'),
('GBR', 'United Kingdom', 'Europe', TRUE, FALSE, 'medium'),
('CAN', 'Canada', 'North America', TRUE, TRUE, 'medium'),
('AUS', 'Australia', 'Oceania', TRUE, FALSE, 'fast'),
('NZL', 'New Zealand', 'Oceania', TRUE, FALSE, 'fast'),
('DEU', 'Germany', 'Europe', TRUE, TRUE, 'slow'),
('FRA', 'France', 'Europe', TRUE, TRUE, 'slow'),
('NLD', 'Netherlands', 'Europe', TRUE, TRUE, 'medium'),
('SGP', 'Singapore', 'Asia', TRUE, TRUE, 'fast'),
('IRL', 'Ireland', 'Europe', TRUE, FALSE, 'medium');

-- Seed test_criteria for PTE variants and Duolingo
INSERT INTO test_criteria (
    test_id, difficulty_reading, difficulty_listening, difficulty_speaking, difficulty_writing,
    test_duration_minutes, speaking_mode, registration_ease, result_speed_days,
    prep_time_recommended_weeks, cost_effectiveness_score,
    us_acceptance_rate, uk_acceptance_rate, canada_acceptance_rate,
    australia_acceptance_rate, europe_acceptance_rate, last_updated
) VALUES
-- PTE Academic
((SELECT id FROM tests WHERE name = 'PTE'), 3, 3, 4, 3, 120, 'ai_recorded', 4, 2, 8, 4, 75.00, 85.00, 90.00, 100.00, 85.00, CURRENT_TIMESTAMP),
-- PTE UKVI/Core
((SELECT id FROM tests WHERE name = 'PTE UKVI'), 3, 3, 4, 3, 120, 'ai_recorded', 3, 2, 8, 4, 0.00, 100.00, 0.00, 0.00, 50.00, CURRENT_TIMESTAMP),
-- PTE Home
((SELECT id FROM tests WHERE name = 'PTE Home'), 2, 2, 3, 2, 90, 'ai_recorded', 5, 2, 4, 5, 0.00, 100.00, 0.00, 0.00, 0.00, CURRENT_TIMESTAMP),
-- Duolingo English Test
((SELECT id FROM tests WHERE name = 'Duolingo'), 2, 2, 3, 2, 60, 'ai_recorded', 5, 2, 4, 5, 70.00, 65.00, 75.00, 80.00, 70.00, CURRENT_TIMESTAMP);

-- ============================================================================
-- COMMENTS FOR DOCUMENTATION
-- ============================================================================

COMMENT ON TABLE organizations IS 'Canonical institution database merged from 4 test providers (TOEFL, IELTS, PTE, Duolingo) via ETL pipeline';
COMMENT ON TABLE org_test_acceptance IS 'Many-to-many bridge table linking organizations to accepted English tests';
COMMENT ON TABLE test_criteria IS 'Qualitative test properties for ML-based recommendation scoring';
COMMENT ON TABLE visa_rules IS 'Immigration eligibility rules by country and visa type';
COMMENT ON TABLE user_profiles IS 'Extended quiz response capture linked to users and sessions';
COMMENT ON TABLE integration_partners IS 'Partner organizations with commission structures and API integrations';
COMMENT ON TABLE partner_services IS 'Specific partner offers and courses with tracking codes';

-- ============================================================================
-- MIGRATION NOTES
-- ============================================================================

-- This schema replaces the SQLite schema with the following enhancements:
-- 1. PostgreSQL-native data types (SERIAL, JSONB, NUMERIC)
-- 2. Proper trigger functions using plpgsql
-- 3. New organizations table for 35,269 institution records
-- 4. Many-to-many org_test_acceptance bridge table
-- 5. test_criteria for ML-based scoring
-- 6. visa_rules for immigration recommendations
-- 7. Extended user_profiles for comprehensive quiz capture
-- 8. integration_partners for enhanced partner management
-- 9. GIN indexes for JSONB columns
-- 10. Comprehensive comments and documentation

-- Migration checklist:
-- [ ] Create PostgreSQL database: testselector_db
-- [ ] Run this schema file: psql -U postgres -d testselector_db -f schema_postgresql.sql
-- [ ] Run ETL pipeline to populate organizations from outputs/ directory
-- [ ] Populate org_test_acceptance from scraped data
-- [ ] Seed test_criteria with qualitative data
-- [ ] Update backend database connection string
-- [ ] Test all API endpoints with PostgreSQL
-- [ ] Backup SQLite database before switching
-- [ ] Monitor query performance and add indexes as needed
