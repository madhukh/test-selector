# TestSelector.com Technical Implementation Document

## Table of Contents

1. [Executive Summary](#executive-summary)

2. [System Architecture Overview](#1-system-architecture-overview)
   - High-Level Architecture (AJAX-based)
   - Component Responsibilities
   - Critical User Flow

3. [AWS Infrastructure Design](#2-aws-infrastructure-design-budget-conscious)
   - Infrastructure Components & Costs
   - Network Architecture
   - Auto-Scaling Configuration

4. [Database Schema Design](#3-database-schema-design)
   - Core Tables Structure
   - Indexing Strategy

5. [API Design & Endpoints](#4-api-design--endpoints-json-only---no-html)
   - Quiz Flow APIs
   - Partner Tracking APIs
   - Admin APIs

6. [Quiz Engine with Lead Capture Wall](#5-quiz-engine-with-lead-capture-wall)
   - Question Flow Logic
   - Lead Capture Wall Implementation
   - Recommendation Algorithm

7. [WordPress Integration & Custom Page Development](#6-wordpress-integration--custom-page-development)
   - 7.1 Creating Custom HTML Pages in WordPress
   - 7.2 WordPress Quiz Integration
   - Header/Footer Template Management
   - SEO Implementation

8. [Partner Integration & Monetization](#7-partner-integration--monetization)
   - Partner Configuration
   - Revenue Optimization Engine
   - Click Tracking & Attribution

9. [WhatsApp/SMS Integration](#8-whatsappsms-integration-via-zoho-campaigns)
   - Zoho Campaigns Automation

10. [Data Collection & Management](#9-data-collection--management)
    - Test Provider Data Sources
    - Geographic Coverage
    - Data Collection Pipeline

11. [Deployment Process](#10-deployment-process)
    - EC2 Instance Setup
    - Database Setup
    - GitHub Actions CI/CD

12. [Monitoring & Analytics](#11-monitoring--analytics)
    - Key Metrics Dashboard
    - Conversion Funnel Tracking
    - CloudWatch Alarms

13. [Security & Compliance](#12-security--compliance)
    - Data Protection
    - API Security

14. [Implementation Timeline](#13-implementation-timeline)
    - Version-Based Implementation Plan

15. [Conclusion](#14-conclusion)

---

## Executive Summary

TestSelector.com is a lead generation platform that captures high-intent users through an intelligent quiz system, requiring email and mobile number before revealing personalized English test recommendations with integrated partner course offerings. The system is designed to handle 500,000+ monthly visitors while generating 10,000+ qualified leads per month on a budget-conscious AWS infrastructure (~$90/month).

**Key Technical Differentiators:**
- Mandatory lead capture wall before results (95%+ capture rate)
- Partner course integration directly in results for immediate monetization
- WhatsApp/SMS follow-up capability for enhanced engagement
- Budget-optimized AWS architecture with auto-scaling capability
- Version-based implementation (v1.0 MVP in 1-2 weeks, full system in 2-3 months)

## 1. System Architecture Overview

### High-Level Architecture (AJAX-based, NO iframe)

```
User Journey Flow:
[WordPress Page at testselector.com] → [Inline Quiz Component] → [AJAX Calls] → [FastAPI at quiz.testselector.com]
       ↓                                        ↓                       ↓                      ↓
  SEO Content                        JavaScript Rendering         Session/Redis        Business Logic

Data Flow:
User Action → JavaScript Event → fetch() API Call → FastAPI Endpoint → JSON Response → DOM Update

Infrastructure Layer:
[CloudFront CDN] → [WordPress/Hostinger at testselector.com] (quiz-app.js, quiz.css)
                   [FastAPI/EC2 18.136.193.4 at quiz.testselector.com] (API endpoints only)
                   [PostgreSQL on EC2] (persistent data - migrate from SQLite)
                   [Redis on EC2] (sessions)

Domain Configuration:
- testselector.com → WordPress/Hostinger (primary site)
- quiz.testselector.com → EC2 18.136.193.4 (FastAPI backend)
- cdn.testselector.com → CloudFlare CDN (static assets - future)
```

### Component Responsibilities

**WordPress (testselector.com on Hostinger) - Content & Landing**
- Homepage with hero section and CTA button to quiz.testselector.com
- SEO-optimized content pages for organic traffic (About, Privacy, Terms, Contact)
- Test comparison content (TOEFL vs IELTS vs PTE)
- Blog and resource content management (future)
- Landing pages for paid campaigns (future)
- Simple script tag inclusion for quiz: `<script src="cdn.testselector.com/quiz-app.js"></script>` (future inline version)
- **Current v0.5**: Homepage CTA opens quiz.testselector.com in new tab
- NO PHP quiz logic, NO WordPress plugin

**JavaScript Quiz Component (Vanilla JS/React) - Frontend**
- Standalone component loaded via CDN
- Renders quiz UI inline on WordPress page
- Handles all user interactions
- Makes AJAX calls to FastAPI backend
- Renders results with partner courses
- Styled with Tailwind CSS

**FastAPI Backend (quiz.testselector.com on EC2 18.136.193.4) - JSON API Only**
- Pure JSON endpoints (NO HTML rendering)
- Quiz logic engine with adaptive questioning
- Session management via Redis
- Recommendation algorithm
- Lead capture and validation
- Partner course matching
- Click tracking
- **Current v0.5**: Running with SQLite, basic quiz flow working at quiz.testselector.com

**Data Layer**
- **PostgreSQL (on EC2)**: Persistent data (leads, requirements, partner courses) - *Migration from SQLite pending*
- **Redis (on EC2)**: Session management and caching - *Setup pending*
- **CloudFlare CDN**: Static assets (quiz-app.js, quiz.css) - *Future*
- **S3**: Database backups only - *Future*

### Critical User Flow

**Current v0.5 Flow (Temporary - During Backend Refactor):**
1. **Discovery**: User lands on testselector.com (WordPress homepage)
2. **CTA Click**: "Take The Free Quiz" button opens quiz.testselector.com in new tab
3. **Quiz Flow**: User completes existing quiz on EC2 subdomain
4. **Lead Capture**: Email + mobile captured (current implementation)
5. **Results**: Test recommendations displayed

**Target v1.0 Flow (After Refactor - Seamless Single-Page):**
1. **Discovery**: User lands on WordPress page (SEO-optimized content)
2. **Quiz Loads**: JavaScript component initializes inline (no iframe, no new tab)
3. **Engagement**: User answers 7-10 adaptive questions (AJAX per question)
4. **Lead Capture Wall**: Modal blocks results until email + mobile provided
5. **Results Render**: Recommendations + partner courses display on same page
6. **Partner Click**: Tracked redirect to partner site for commission

**Key Advantage**: User never leaves WordPress domain, entire quiz feels native to the site.

### WordPress Implementation Details (v0.5 - Current)

**WordPress Setup on Hostinger**
- Domain: testselector.com
- Theme: Twenty Twenty-Five (default WordPress theme)
- Custom blank template: `wp-custom-template-custom-template-blank`
- Content delivery: Gutenberg HTML blocks wrapped in `<!-- wp:html -->` tags

**Pages Implemented:**
1. **Homepage** (ID: 47)
   - Hero section with gradient text and CTA
   - Test comparison cards (TOEFL, IELTS, PTE, Duolingo)
   - Full-width Tailwind CSS styling
   - External link to quiz.testselector.com

2. **Privacy Policy** (ID: 49)
   - Comprehensive legal content
   - Simple text-based layout with clear headings
   - GDPR-compliant information collection disclosure
   - Contact: privacy@testselector.com

3. **Terms of Service** (ID: 50)
   - Detailed legal disclaimers
   - User responsibilities and limitations of liability
   - Simple text-based layout
   - Contact: legal@testselector.com

**Technical Implementation:**
- **Nuclear CSS Strategy**: Aggressive CSS overrides to hide all WordPress theme elements (header, footer, navigation, titles)
- **Gutenberg HTML Blocks**: All content wrapped in `<!-- wp:html -->` blocks to prevent wpautop filter from corrupting HTML structure
- **Tailwind CSS**: Loaded via CDN for consistent styling
- **Custom Header/Footer**: Injected via wrapper function with TestSelector branding
- **Full-Width Layout**: Forced via CSS overrides to remove WordPress container constraints

**Scripts:**
- `create_blank_template.py`: Core wrapper function with nuclear CSS and Tailwind setup
- `update_all_pages_nuclear.py`: Batch update script for all pages
- `assign_blank_template_auto.py`: Template assignment via REST API

**WordPress REST API Usage:**
- Authentication: HTTP Basic Auth with application password
- Page updates: POST to `/wp-json/wp/v2/pages/{id}`
- Template assignment: Separate API call to set custom template
- Settings updates: POST to `/wp-json/wp/v2/settings` for homepage configuration

## 2. AWS Infrastructure Design (Budget-Conscious)

### Infrastructure Components & Costs

```
Service              | Instance Type    | Monthly Cost | Purpose
---------------------|------------------|--------------|------------------------
EC2                  | t3.small         | $15          | FastAPI application
RDS PostgreSQL       | db.t3.micro      | $12          | Primary database
ElastiCache Redis    | cache.t3.micro   | $15          | Sessions & caching
Application LB       | Standard         | $20          | Load balancing
CloudFront          | Pay-as-you-go    | $10          | Global CDN
S3                  | Standard         | $5           | Backups & assets
CloudWatch          | Basic            | $5           | Monitoring
Route 53            | 1 hosted zone    | $0.50        | DNS management
Elastic IP          | 1 IP             | $3.60        | Static IP
---------------------|------------------|--------------|------------------------
TOTAL               |                  | ~$86-90      | Within budget
```

### Network Architecture

```
VPC Configuration:
- Region: us-east-1 (lowest costs)
- Availability Zones: 2 (us-east-1a, us-east-1b)
- Public Subnet: EC2 instance, NAT Gateway
- Private Subnet: RDS, ElastiCache
- Security Groups: Restrictive ingress rules
```

### Auto-Scaling Configuration

```yaml
EC2 Auto-Scaling:
  Min Instances: 1
  Desired: 1
  Max: 3
  Scale-Up: CPU > 70% for 2 minutes
  Scale-Down: CPU < 30% for 10 minutes
  
RDS Read Replicas: (Future enhancement)
  Add when: Daily active users > 10,000
```

## 3. Database Schema Design

### Core Tables Structure

```sql
-- Quiz and Lead Management
quiz_sessions (
  id UUID PRIMARY KEY,
  started_at TIMESTAMP,
  completed_at TIMESTAMP,
  answers JSONB,  -- {q1: 'answer1', q2: 'answer2', ...}
  user_agent TEXT,
  ip_address INET,
  referrer TEXT
)

leads (
  id SERIAL PRIMARY KEY,
  quiz_session_id UUID REFERENCES quiz_sessions,
  email VARCHAR(255) UNIQUE NOT NULL,
  mobile_number VARCHAR(20) NOT NULL,  -- E.164 format
  country_code VARCHAR(3),
  whatsapp_consent BOOLEAN DEFAULT false,
  marketing_consent BOOLEAN DEFAULT true,
  created_at TIMESTAMP DEFAULT NOW(),
  lead_score INTEGER,  -- 0-100 based on quiz responses
  goal_type VARCHAR(50)  -- 'education', 'immigration', 'professional'
)

recommendations (
  id SERIAL PRIMARY KEY,
  lead_id INTEGER REFERENCES leads,
  primary_test VARCHAR(50),  -- 'TOEFL', 'IELTS', etc.
  secondary_test VARCHAR(50),
  confidence_score DECIMAL(3,2),  -- 0.00-1.00
  reasons JSONB,  -- Array of reason strings
  partner_courses_shown JSONB,  -- IDs of partner courses displayed
  created_at TIMESTAMP DEFAULT NOW()
)

-- Partner Management
partner_courses (
  id SERIAL PRIMARY KEY,
  partner_name VARCHAR(100),  -- 'Galvanize', 'ETS'
  course_name VARCHAR(255),
  test_type VARCHAR(50),
  price DECIMAL(10,2),
  discount_percentage INTEGER,
  commission_rate DECIMAL(4,2),  -- 0.20 for 20%
  landing_url TEXT,
  features JSONB,  -- ['Live Classes', 'Mock Tests', ...]
  is_active BOOLEAN DEFAULT true
)

partner_clicks (
  id SERIAL PRIMARY KEY,
  lead_id INTEGER REFERENCES leads,
  partner_course_id INTEGER REFERENCES partner_courses,
  clicked_at TIMESTAMP DEFAULT NOW(),
  converted BOOLEAN DEFAULT false,
  commission_earned DECIMAL(10,2)
)

-- Test and Requirements Data
tests (
  id SERIAL PRIMARY KEY,
  name VARCHAR(50),  -- 'TOEFL', 'IELTS'
  current_version VARCHAR(20),
  format_options JSONB,  -- ['iBT', 'Home Edition', 'Paper']
  pricing_range VARCHAR(50),  -- '$195-245'
  validity_years INTEGER DEFAULT 2
)

test_requirements (
  id SERIAL PRIMARY KEY,
  country VARCHAR(100),
  purpose VARCHAR(50),  -- 'education', 'immigration', 'professional'
  test_id INTEGER REFERENCES tests,
  minimum_score JSONB,  -- {overall: 80, speaking: 20, ...}
  notes TEXT
)

-- ============================================================================
-- RECOMMENDATION ENGINE DATA TABLES (FROM feature/improvements)
-- ============================================================================
-- Supporting 35,269 institutions from 4 test providers (TOEFL, IELTS, PTE, Duolingo)

-- 1. Organizations (Canonical Institution Database)
-- Merged from TOEFL (14,749), IELTS (12,608), PTE (3,894), Duolingo (4,018) datasets
CREATE TABLE organizations (
  org_id SERIAL PRIMARY KEY,
  canonical_name VARCHAR(500) NOT NULL,
  org_type VARCHAR(50),  -- 'university', 'government_body', 'employer', 'professional_body'
  country VARCHAR(100) NOT NULL,
  region VARCHAR(100),  -- 'North America', 'Europe', 'Asia Pacific'
  website VARCHAR(500),
  verified_status BOOLEAN DEFAULT false,
  data_sources JSONB,  -- {'toefl': true, 'ielts': false, 'pte': true, 'duolingo': true}
  raw_names JSONB,  -- {'toefl': 'Stanford Univ', 'duolingo': 'Stanford University'}
  metadata JSONB,  -- Flexible field for institution-specific data
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- 2. Organization-Test Acceptance (Many-to-Many Bridge Table)
-- Links organizations to tests they accept
CREATE TABLE org_test_acceptance (
  acceptance_id SERIAL PRIMARY KEY,
  org_id INTEGER NOT NULL REFERENCES organizations(org_id) ON DELETE CASCADE,
  test_id INTEGER NOT NULL REFERENCES tests(id) ON DELETE CASCADE,
  acceptance_status VARCHAR(20) DEFAULT 'accepted',  -- 'accepted', 'preferred', 'conditional'
  minimum_score JSONB,  -- {'overall': 80, 'speaking': 20, 'writing': 20}
  program_specific_requirements JSONB,  -- Different scores for different programs
  last_verified_date DATE,
  source_url VARCHAR(500),
  notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(org_id, test_id)  -- Prevent duplicate relationships
);

-- 3. Test Criteria (Qualitative Test Properties for ML Scoring)
CREATE TABLE test_criteria (
  criteria_id SERIAL PRIMARY KEY,
  test_id INTEGER UNIQUE NOT NULL REFERENCES tests(id) ON DELETE CASCADE,
  difficulty_level DECIMAL(3,2),  -- 0.00-1.00 (normalized difficulty)
  suitability_scores JSONB,  -- {'academic': 0.95, 'immigration': 0.80, 'professional': 0.60}
  speaking_mode VARCHAR(50),  -- 'human_examiner', 'ai_recorded', 'video_interview'
  test_duration_minutes INTEGER,
  preparation_time_recommended_hours INTEGER,
  ai_scoring BOOLEAN DEFAULT false,
  same_day_results BOOLEAN DEFAULT false,
  created_at TIMESTAMP DEFAULT NOW()
);

-- 4. Visa Rules (Immigration-Specific Recommendations)
CREATE TABLE visa_rules (
  rule_id SERIAL PRIMARY KEY,
  country VARCHAR(100) NOT NULL,
  visa_type VARCHAR(100) NOT NULL,  -- 'Skilled Worker', 'Student Visa', 'Express Entry'
  accepted_tests JSONB,  -- [1, 2, 4] (test_ids)
  minimum_scores JSONB,  -- {'IELTS': {'overall': 6.5}, 'TOEFL': {'overall': 90}}
  point_values JSONB,  -- Points awarded for different score bands
  special_requirements TEXT,
  effective_date DATE,
  expiry_date DATE,
  created_at TIMESTAMP DEFAULT NOW()
);

-- 5. User Profiles (Multi-Persona Quiz Data Capture)
CREATE TABLE user_profiles (
  profile_id SERIAL PRIMARY KEY,
  lead_id INTEGER REFERENCES leads(id) ON DELETE SET NULL,
  quiz_session_id UUID REFERENCES quiz_sessions(id),
  persona_type VARCHAR(20) NOT NULL,  -- 'student', 'immigrant', 'professional'

  -- Student-specific fields
  target_countries JSONB,  -- ['USA', 'UK', 'Canada']
  target_universities JSONB,  -- [{'name': 'Stanford', 'program': 'CS'}]
  study_level VARCHAR(50),  -- 'undergraduate', 'graduate', 'phd'

  -- Immigrant-specific fields
  target_country VARCHAR(100),
  visa_type VARCHAR(100),
  current_country VARCHAR(100),

  -- Professional-specific fields
  profession VARCHAR(100),
  target_state VARCHAR(100),
  licensing_body VARCHAR(100),
  education_country VARCHAR(100),

  -- Common fields
  timeline VARCHAR(50),  -- '<1 week', '2-3 weeks', '>3 weeks'
  test_location_preference VARCHAR(20),  -- 'home', 'center', 'either'
  test_experience VARCHAR(50),
  created_at TIMESTAMP DEFAULT NOW()
);
```

### Indexing Strategy

```sql
-- Performance-critical indexes (existing)
CREATE INDEX idx_leads_email ON leads(email);
CREATE INDEX idx_leads_created ON leads(created_at DESC);
CREATE INDEX idx_quiz_sessions_completed ON quiz_sessions(completed_at);
CREATE INDEX idx_partner_clicks_lead ON partner_clicks(lead_id);
CREATE INDEX idx_recommendations_lead ON recommendations(lead_id);

-- New indexes for recommendation engine (FROM feature/improvements)
CREATE INDEX idx_organizations_country ON organizations(country);
CREATE INDEX idx_organizations_type ON organizations(org_type);
CREATE INDEX idx_organizations_canonical_name ON organizations USING gin(to_tsvector('english', canonical_name));
CREATE INDEX idx_org_test_acceptance_org ON org_test_acceptance(org_id);
CREATE INDEX idx_org_test_acceptance_test ON org_test_acceptance(test_id);
CREATE INDEX idx_visa_rules_country_type ON visa_rules(country, visa_type);
CREATE INDEX idx_user_profiles_persona ON user_profiles(persona_type);
CREATE INDEX idx_user_profiles_lead ON user_profiles(lead_id);
```

### Database Relationships

**Quiz Flow**: `quiz_sessions` → `leads` → `user_profiles` → `recommendations` → `partner_clicks`

**Recommendation Engine**: `user_profiles` → `tests` (via `test_criteria` + `visa_rules`) → `organizations` (via `org_test_acceptance`)

**Data Integrity**:
- `org_test_acceptance` table prevents duplicate organization-test relationships via UNIQUE constraint
- Cascade deletes ensure referential integrity when organizations or tests are removed
- JSONB fields provide flexibility for evolving requirements without schema migrations

### 🎯 IMPLEMENTATION STATUS (October 31, 2025)

**PostgreSQL Schema**: ✅ **COMPLETE**
- **File**: `quiz_application/database/schema_postgresql.sql` (732 lines)
- **Tables**: 18 comprehensive tables including:
  - Core: tests, countries, organizations, org_test_acceptance
  - User Data: users, user_profiles, quiz_responses, recommendations
  - Partners: integration_partners, partner_services
  - Analytics: recommendation_feedback, test_criteria, visa_rules
- **Features**: Triggers, indexes, JSONB support, GIN indexes
- **Status**: Ready for deployment

**Data ETL**: ✅ **MOSTLY COMPLETE**
- **Extract**: 35,269 raw records from 4 test providers (TOEFL, IELTS, PTE, Duolingo)
- **Transform**: Merged, filtered, deduplicated → 20,485 educational institutions
- **Output File**: `unique_universities.csv` (1.7MB)
- **Columns**: org_name, org_type, country, TOEFL, IELTS, PTE, Duolingo, city, state, pin
- **Status**: Ready for PostgreSQL import

**Next Steps**:
1. Install PostgreSQL 15+ (EC2 or local)
2. Create database and run schema
3. Import unique_universities.csv → organizations + org_test_acceptance tables
4. Update FastAPI backend from SQLite to PostgreSQL
5. Test recommendation engine with 20,485 real institutions

---

## 4. API Design & Endpoints (JSON Only - NO HTML)

### Quiz Flow APIs

```python
# 1. Start Quiz Session
POST /api/v1/quiz/start
Request: {}
Response: {
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "expires_at": "2025-10-07T12:00:00Z"
}

# 2. Get Next Question (based on previous answers)
POST /api/v1/quiz/question
Request: {
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "answers": {
    "q1": "Study Abroad",
    "q2": "USA"
  }
}
Response: {
  "question_id": "q3",
  "question_text": "What is your program level?",
  "question_type": "single_choice",
  "options": ["Undergraduate", "Graduate", "PhD"],
  "progress": 0.375,
  "is_final": false
}

# 3. Lead Capture (MANDATORY before results)
POST /api/v1/quiz/capture-lead
Request: {
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "mobile_number": "+919876543210",
  "whatsapp_consent": true,
  "marketing_consent": true
}
Response: {
  "lead_id": 12345,
  "status": "captured",
  "allow_results": true
}

# 4. Get Results (only accessible if lead captured)
GET /api/v1/quiz/results/550e8400-e29b-41d4-a716-446655440000
Response: {
  "recommendations": [
    {
      "test_name": "IELTS Academic",
      "confidence_score": 0.92,
      "reasons": [
        "Accepted by all UK universities",
        "Preferred by Commonwealth universities",
        "Available in computer and paper format"
      ],
      "score_requirement": {
        "overall": 6.5,
        "individual": 6.0
      },
      "partner_courses": [
        {
          "course_id": 101,
          "partner_name": "Galvanize Test Prep",
          "course_title": "IELTS Mastery Program",
          "price": "$499",
          "discount": "20% OFF - Sister Company",
          "features": ["Live Classes", "Mock Tests", "Score Guarantee"],
          "cta_text": "Start Free Trial",
          "tracking_url": "/api/v1/partners/click/101?lead=12345"
        }
      ]
    }
  ],
  "alternative_tests": ["TOEFL iBT", "PTE Academic"]
}
```

### Partner Tracking APIs

```python
# Track partner link clicks
POST /api/v1/partners/track-click
Body: {
  "lead_id": 12345,
  "partner_course_id": 101
}

# Webhook for partner conversions
POST /api/v1/partners/conversion-webhook
Headers: { "X-Partner-Key": "secret-key" }
Body: {
  "lead_email": "user@example.com",
  "course_id": 101,
  "converted": true,
  "order_value": 499.00
}
```

### Admin APIs (Protected)

```python
# Export leads
GET /api/v1/admin/leads/export?from=2024-01-01&to=2024-01-31
Authorization: Bearer {admin-token}

# Update partner course
PUT /api/v1/admin/partners/courses/{id}
Authorization: Bearer {admin-token}
```

## 5. Quiz Engine with Lead Capture Wall

### Question Flow Logic

```python
class QuizEngine:
    def get_next_question(session_data):
        answered = len(session_data.answers)
        
        # Question routing based on purpose
        if answered == 0:
            return questions.PURPOSE_SELECTION
        
        if session_data.purpose == "education":
            if answered == 1:
                return questions.TARGET_COUNTRY
            elif answered == 2:
                return questions.DEGREE_LEVEL
            # ... more education-specific questions
        
        elif session_data.purpose == "immigration":
            if answered == 1:
                return questions.DESTINATION_COUNTRY
            elif answered == 2:
                return questions.VISA_TYPE
            # ... immigration-specific questions
        
        # After 7-10 questions, return None to trigger lead capture
        if answered >= 7:
            return None  # Triggers lead capture wall
```

### Lead Capture Wall Implementation (Zoho Forms)

```javascript
// Frontend JavaScript (in WordPress plugin)  
async function showLeadCaptureWall() {
    const modal = `
        <div class="lead-capture-modal">
            <h2>You're one step away from your personalized recommendations!</h2>
            <p>Enter your details to see which English test is perfect for you</p>
            
            <!-- Zoho Forms Embed -->
            <div id="zoho-form-container"></div>
        </div>
    `;
    
    // Show modal, prevent closing without submission
    showModal(modal, { closable: false });
    
    // Embed Zoho Form with session data
    embedZohoForm(sessionId);
    
    // Listen for Zoho form submission
    window.addEventListener('message', handleZohoFormSubmission);
}

function embedZohoForm(sessionId) {
    // Zoho form includes: Email, Mobile, WhatsApp consent
    // Hidden fields: session_id, quiz_answers
    const zohoFormHTML = `
        <script type="text/javascript" src="https://forms.zohopublic.com/testselector/form/QuizLeadCapture/formperma/[FORM_ID]/script"></script>
        <script>
            // Pass session data to Zoho form
            zf_SetCustomVariable('session_id', '${sessionId}');
            zf_SetCustomVariable('quiz_data', JSON.stringify(quizAnswers));
        </script>
    `;
    document.getElementById('zoho-form-container').innerHTML = zohoFormHTML;
}
```

### Recommendation Algorithm with Partner Matching

```python
def generate_recommendations(session_data, lead_data):
    # Calculate test scores
    test_scores = {}
    for test in AVAILABLE_TESTS:
        score = calculate_test_score(test, session_data)
        test_scores[test] = score
    
    # Sort by score
    ranked_tests = sorted(test_scores.items(), key=lambda x: x[1], reverse=True)
    
    # Get top 2 recommendations
    recommendations = []
    for test_name, score in ranked_tests[:2]:
        # Find matching partner courses
        partner_courses = find_partner_courses(
            test=test_name,
            budget=session_data.get('budget'),
            timeline=session_data.get('timeline')
        )
        
        # Optimize partner selection for revenue
        optimized_courses = optimize_partner_selection(
            courses=partner_courses,
            lead_score=lead_data.lead_score,
            max_courses=3
        )
        
        recommendations.append({
            'test': test_name,
            'confidence': score,
            'reasons': generate_reasons(test_name, session_data),
            'partner_courses': optimized_courses
        })
    
    return recommendations

def optimize_partner_selection(courses, lead_score, max_courses=3):
    """
    Balance relevance with commission rate for revenue optimization
    """
    for course in courses:
        # Calculate combined score
        relevance_weight = 0.6
        commission_weight = 0.4
        
        course['optimization_score'] = (
            relevance_weight * course['relevance_score'] +
            commission_weight * course['commission_rate']
        )
    
    # Sort by optimization score and return top courses
    return sorted(courses, 
                 key=lambda x: x['optimization_score'], 
                 reverse=True)[:max_courses]
```

## 6. WordPress Integration & Custom Page Development

### 6.1 Creating Custom HTML Pages in WordPress (Complete Guide)

This section documents the complete workflow for creating fully custom HTML pages in WordPress that bypass theme styling and render custom Tailwind CSS-based designs.

#### The WordPress Challenge

WordPress themes automatically inject:
- Theme headers, footers, and navigation
- Page titles and meta elements
- Container wrappers that constrain width
- Theme-specific CSS that conflicts with custom designs
- The `wpautop` filter that corrupts clean HTML

#### Solution Architecture: Nuclear CSS + Gutenberg HTML Blocks

**Strategy**: Use WordPress REST API to create pages with custom HTML wrapped in Gutenberg HTML blocks, protected by aggressive CSS overrides.

#### Step 1: Create Custom Blank Template (One-Time Setup)

**File**: `create_blank_template.py`

```python
#!/usr/bin/env python3
import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com"
USERNAME = "your-username"
PASSWORD = "your-app-password"  # WordPress Application Password

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Nuclear CSS to hide all WordPress theme elements
NUCLEAR_CSS = """
<style id="testselector-override">
/* Hide WordPress admin bar */
#wpadminbar { display: none !important; }

/* Hide WordPress theme headers (but preserve .testselector-header) */
.site-header,
header.site-header,
header:not(.testselector-header),
#masthead,
.wp-block-navigation,
.wp-site-blocks > header:not(.testselector-header) {
    display: none !important;
    visibility: hidden !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Show our custom header */
header.testselector-header {
    display: block !important;
    visibility: visible !important;
}

/* Hide WordPress theme footers (but preserve .testselector-footer) */
.site-footer,
footer:not(.testselector-footer),
#colophon,
.wp-site-blocks > footer:not(.testselector-footer) {
    display: none !important;
    visibility: hidden !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Show our custom footer */
footer.testselector-footer {
    display: block !important;
    visibility: visible !important;
}

/* Hide WordPress auto-generated page titles */
.entry-title,
.page-title,
.wp-block-post-title,
h1.entry-title,
article > h1:first-child {
    display: none !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Force full width - remove ALL container constraints */
.site-content,
#content,
.content-area,
main,
article,
.entry-content,
.container,
.wrap {
    max-width: 100% !important;
    width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* Force body full width */
body {
    margin: 0 !important;
    padding: 0 !important;
    width: 100% !important;
    max-width: 100% !important;
}

/* Hide sidebars */
.sidebar,
.widget-area,
aside {
    display: none !important;
}
</style>
"""

def wrap_with_nuclear_override(content_html: str) -> str:
    """
    Wrap content with nuclear CSS override and Tailwind setup.
    CRITICAL: Wrap in Gutenberg HTML block to prevent wpautop corruption.
    """
    full_html = f'''<!-- Tailwind CSS -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Tailwind Config -->
<script>
  tailwind.config = {{
    theme: {{
      extend: {{
        colors: {{
          'brand-navy': '#222f40',
          'brand-blue': '#3498db',
          'brand-green': '#27ae60',
        }},
        fontFamily: {{
          sans: ['Nunito', 'system-ui', 'sans-serif'],
        }}
      }}
    }}
  }}
</script>

<!-- Google Fonts: Nunito -->
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

{NUCLEAR_CSS}

<!-- Custom Content -->
{content_html}'''

    # Wrap in Gutenberg HTML block to prevent wpautop processing
    return f'<!-- wp:html -->\n{full_html}\n<!-- /wp:html -->'

def update_page_with_nuclear_option(page_id: int, title: str, content_html: str) -> bool:
    """Update WordPress page with nuclear CSS override"""
    full_content = wrap_with_nuclear_override(content_html)

    page_data = {
        "title": title,
        "content": full_content,
        "status": "publish",
        "template": "wp-custom-template-custom-template-blank"  # Custom blank template
    }

    response = requests.post(
        f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
        json=page_data,
        auth=auth
    )

    return response.status_code == 200
```

**Key Insights**:

1. **Gutenberg HTML Block Wrapper**: `<!-- wp:html -->content<!-- /wp:html -->` prevents WordPress `wpautop` filter from adding unwanted `<p>` and `<br>` tags.

2. **Nuclear CSS Strategy**: Use `:not(.testselector-header)` and `:not(.testselector-footer)` selectors to hide all WordPress theme headers/footers while preserving custom ones.

3. **Custom Template**: Must be created via WordPress admin (Appearance > Editor > Templates). Template content is simply `<!-- wp:post-content /-->`.

#### Step 2: Create HTML Template Files

**Directory Structure**:
```
wordpress-setup/
├── templates/
│   ├── homepage/
│   │   └── home.html
│   ├── test-guides/
│   │   ├── toefl.html
│   │   ├── ielts.html
│   │   ├── pte.html
│   │   └── duolingo.html
│   └── supporting-pages/
│       ├── privacy.html
│       └── terms.html
└── scripts/
    ├── create_blank_template.py
    └── update_all_pages_nuclear.py
```

**Template HTML Structure** (e.g., `toefl.html`):

```html
<!-- Tailwind CSS CDN -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Google Fonts: Nunito -->
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

<!-- Tailwind Config -->
<script>
  tailwind.config = {
    theme: {
      extend: {
        colors: {
          'brand-navy': '#222f40',
          'brand-blue': '#3498db',
          'brand-green': '#27ae60',
        },
        fontFamily: { 'sans': ['Nunito', 'system-ui', 'sans-serif'] }
      }
    }
  }
</script>

<!-- Schema.org Article Markup (for SEO) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "TOEFL iBT Complete Guide 2025",
  "description": "Complete TOEFL guide...",
  "author": {
    "@type": "Organization",
    "name": "TestSelector"
  },
  "datePublished": "2025-10-08",
  "dateModified": "2025-10-08"
}
</script>

<div class="min-h-screen bg-white">
  <!-- CRITICAL: Use testselector-header class to bypass nuclear CSS -->
  <header class="testselector-header sticky top-0 z-50 bg-white/90 backdrop-blur-lg border-b border-gray-200">
    <div class="mx-auto max-w-7xl px-6 py-4">
      <div class="flex items-center justify-between">
        <a href="/" class="flex items-center gap-3">
          <img src="https://testselector.com/wp-content/uploads/2025/10/logo-header-1.png"
               alt="TestSelector" class="h-10 w-auto">
        </a>
        <nav class="flex items-center gap-8">
          <a href="/" class="text-gray-600 hover:text-brand-navy font-semibold">Home</a>
          <a href="http://quiz.testselector.com"
             class="bg-gradient-to-r from-brand-blue to-blue-500 text-white font-bold px-8 py-3 rounded-xl">
            Take Quiz →
          </a>
        </nav>
      </div>
    </div>
  </header>

  <!-- Hero Section -->
  <section class="py-16 px-4 bg-gradient-to-br from-brand-navy to-brand-blue">
    <div class="max-w-5xl mx-auto text-center">
      <h1 class="text-5xl md:text-6xl font-black text-white mb-6">
        TOEFL iBT Complete Guide 2025
      </h1>
      <p class="text-xl text-blue-100">
        Everything you need to know about the TOEFL test
      </p>
    </div>
  </section>

  <!-- Content sections... -->

  <!-- CRITICAL: Use testselector-footer class to bypass nuclear CSS -->
  <footer class="testselector-footer py-16 bg-gray-900 border-t border-gray-800">
    <div class="max-w-7xl mx-auto px-6">
      <div class="grid md:grid-cols-4 gap-8">
        <!-- Footer content -->
      </div>
    </div>
  </footer>
</div>
```

**Critical Requirements**:

1. **Header Class**: `<header class="testselector-header ...">` - MUST include this class or header will be hidden
2. **Footer Class**: `<footer class="testselector-footer ...">` - MUST include this class or footer will be hidden
3. **No HTML Wrappers**: Don't include `<!DOCTYPE>`, `<html>`, `<head>`, `<body>` - WordPress handles these
4. **Tailwind Config**: Include inline to ensure custom colors are available
5. **Schema Markup**: Add JSON-LD structured data for SEO

#### Step 3: Batch Deployment Script

**File**: `update_all_pages_nuclear.py`

```python
#!/usr/bin/env python3
import requests
from requests.auth import HTTPBasicAuth

# Import nuclear CSS wrapper from create_blank_template
exec(open('create_blank_template.py').read())

# All pages to update
PAGES = [
    (47, "Home", "templates/homepage/home.html"),
    (136, "TOEFL Guide", "templates/test-guides/toefl.html"),
    (137, "IELTS Guide", "templates/test-guides/ielts.html"),
    (138, "PTE Guide", "templates/test-guides/pte.html"),
    (140, "Duolingo Guide", "templates/test-guides/duolingo.html"),
    (49, "Privacy Policy", "templates/supporting-pages/privacy.html"),
    (50, "Terms of Service", "templates/supporting-pages/terms.html"),
]

for page_id, title, template_file in PAGES:
    print(f"📄 Updating: {title} (ID: {page_id})")

    # Read template
    with open(template_file, 'r') as f:
        content = f.read()

    # Update page
    if update_page_with_nuclear_option(page_id, title, content):
        print(f"   ✅ Success!")
    else:
        print(f"   ❌ Failed")
```

#### Step 4: SEO Implementation

**Meta Descriptions** (via WordPress REST API):

```python
#!/usr/bin/env python3
import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com"
auth = HTTPBasicAuth(USERNAME, PASSWORD)

META_DESCRIPTIONS = {
    47: "Find your perfect English test in 3 minutes. Get personalized TOEFL, IELTS, PTE or Duolingo recommendations.",
    136: "Complete TOEFL iBT guide 2025: test format, scoring, acceptance, prep tips.",
    # ... more pages
}

for page_id, meta_description in META_DESCRIPTIONS.items():
    response = requests.post(
        f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
        json={"excerpt": meta_description},  # WordPress uses excerpt for meta description
        auth=auth
    )
```

#### Common Pitfalls & Solutions

**Problem 1: wpautop Filter Corruption**
- **Symptom**: Random `<p>` and `<br>` tags appear in HTML
- **Solution**: Wrap all content in `<!-- wp:html -->content<!-- /wp:html -->`

**Problem 2: Headers/Footers Not Visible**
- **Symptom**: Custom headers/footers don't appear on page
- **Solution**: Ensure classes are `testselector-header` and `testselector-footer`

**Problem 3: Page Titles Appear Above Content**
- **Symptom**: WordPress shows auto-generated H1 title
- **Solution**: Nuclear CSS hides `.entry-title`, `.wp-block-post-title`, etc.

**Problem 4: Content Width Constrained**
- **Symptom**: Content doesn't extend full width
- **Solution**: Nuclear CSS forces `max-width: 100% !important` on all containers

**Problem 5: Theme Styles Bleeding Through**
- **Symptom**: Unexpected colors, fonts, spacing
- **Solution**: Load Tailwind CSS and custom fonts, use `!important` in nuclear CSS

#### Testing Checklist

After deploying pages, verify:

- [ ] Header visible with logo and navigation
- [ ] Footer visible with all links
- [ ] No WordPress theme header/footer visible
- [ ] No auto-generated page title above content
- [ ] Content extends full width (no containers)
- [ ] Tailwind classes working correctly
- [ ] Custom fonts loaded (Nunito)
- [ ] Schema markup present in page source
- [ ] Meta descriptions visible in page source (`<meta name="description">`)
- [ ] No unexpected `<p>` or `<br>` tags in HTML structure

#### WordPress REST API Reference

**Update Page Content**:
```bash
curl -X POST "https://testselector.com/wp-json/wp/v2/pages/47" \
  -u "username:app-password" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Home",
    "content": "<!-- wp:html -->...<!-- /wp:html -->",
    "status": "publish"
  }'
```

**Assign Custom Template**:
```bash
curl -X POST "https://testselector.com/wp-json/wp/v2/pages/47" \
  -u "username:app-password" \
  -H "Content-Type: application/json" \
  -d '{"template": "wp-custom-template-custom-template-blank"}'
```

**Set Homepage**:
```bash
curl -X POST "https://testselector.com/wp-json/wp/v2/settings" \
  -u "username:app-password" \
  -H "Content-Type: application/json" \
  -d '{
    "show_on_front": "page",
    "page_on_front": 47
  }'
```

---

### 6.2 Header/Footer Template Management (Component-Based System - IMPLEMENTED)

**Problem**: Maintaining consistent headers and footers across multiple pages requires updating each file individually when changes are needed.

**Solution**: Centralized component files with automated update scripts that inject changes across all pages.

**Status**: ✅ IMPLEMENTED (October 2025)
- Component files created in `templates/_components/`
- Update scripts `update_headers_consistent.py` and `update_footers_consistent.py` operational
- All 7 pages now using shared header and footer components

#### Directory Structure

```
wordpress-setup/
├── templates/
│   ├── components/
│   │   ├── header.html          # Shared header component
│   │   └── footer.html          # Shared footer component
│   ├── homepage/
│   │   └── home-content.html    # Homepage-specific content only
│   ├── test-guides/
│   │   ├── toefl-content.html   # TOEFL-specific content only
│   │   ├── ielts-content.html
│   │   ├── pte-content.html
│   │   └── duolingo-content.html
│   └── generated/               # Final pages with header/footer injected
│       ├── home.html
│       ├── toefl.html
│       ├── ielts.html
│       ├── pte.html
│       └── duolingo.html
└── scripts/
    ├── build_pages.py           # Combines components + content
    └── deploy_pages.py          # Deploys to WordPress
```

#### Shared Header Component

**File**: `templates/components/header.html`

```html
<!-- Tailwind CSS CDN -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Google Fonts: Nunito -->
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

<!-- Tailwind Config -->
<script>
  tailwind.config = {
    theme: {
      extend: {
        colors: {
          'brand-navy': '#222f40',
          'brand-blue': '#3498db',
          'brand-green': '#27ae60',
        },
        fontFamily: { 'sans': ['Nunito', 'system-ui', 'sans-serif'] }
      }
    }
  }
</script>

<style>* { font-family: 'Nunito', system-ui, sans-serif; }</style>

<div class="min-h-screen bg-white">
  <!-- CRITICAL: testselector-header class required -->
  <header class="testselector-header sticky top-0 z-50 bg-white/90 backdrop-blur-lg border-b border-gray-200 shadow-sm">
    <div class="mx-auto max-w-7xl px-6 py-4 lg:px-8">
      <div class="flex items-center justify-between">
        <a href="/" class="flex items-center gap-3">
          <img src="https://testselector.com/wp-content/uploads/2025/10/logo-header-1.png"
               alt="TestSelector" class="h-10 w-auto">
        </a>
        <nav class="flex items-center gap-8">
          <a href="/" class="text-gray-600 hover:text-brand-navy font-semibold">Home</a>
          <a href="http://quiz.testselector.com"
             class="bg-gradient-to-r from-brand-blue to-blue-500 text-white font-bold px-8 py-3 rounded-xl shadow-lg hover:shadow-xl transition-all duration-200 transform hover:scale-[1.02]">
            Take Quiz →
          </a>
        </nav>
      </div>
    </div>
  </header>
```

#### Shared Footer Component

**File**: `templates/components/footer.html`

```html
  <!-- CRITICAL: testselector-footer class required -->
  <footer class="testselector-footer py-16 bg-gray-900 border-t border-gray-800">
    <div class="max-w-7xl mx-auto px-6">
      <div class="grid md:grid-cols-4 gap-8 mb-12">
        <!-- Brand -->
        <div>
          <a href="/" class="flex items-center gap-3 mb-4">
            <img src="https://testselector.com/wp-content/uploads/2025/10/logo-header-1.png"
                 alt="TestSelector" class="h-10 w-auto brightness-200">
          </a>
          <p class="text-sm text-gray-400 leading-relaxed">
            Helping students find the right English proficiency test based on their unique situation and goals.
          </p>
        </div>

        <!-- Test Guides -->
        <div>
          <h3 class="text-white font-bold text-lg mb-4">Test Guides</h3>
          <ul class="space-y-2">
            <li><a href="/toefl-guide/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">TOEFL Guide</a></li>
            <li><a href="/ielts-guide/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">IELTS Guide</a></li>
            <li><a href="/pte-guide/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">PTE Guide</a></li>
            <li><a href="/duolingo-guide/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">Duolingo English Test</a></li>
          </ul>
        </div>

        <!-- Tools -->
        <div>
          <h3 class="text-white font-bold text-lg mb-4">Tools</h3>
          <ul class="space-y-2">
            <li><a href="http://quiz.testselector.com" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">Test Selector Quiz</a></li>
          </ul>
        </div>

        <!-- Legal -->
        <div>
          <h3 class="text-white font-bold text-lg mb-4">Company</h3>
          <ul class="space-y-2">
            <li><a href="/privacy-policy/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">Privacy Policy</a></li>
            <li><a href="/terms-of-service/" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">Terms of Service</a></li>
            <li><a href="mailto:support@testselector.com" class="text-gray-400 hover:text-blue-400 transition-colors text-sm">Contact Us</a></li>
          </ul>
        </div>
      </div>

      <!-- Copyright -->
      <div class="border-t border-gray-800 pt-8 text-center">
        <p class="text-sm text-gray-500">
          © 2025 TestSelector. All rights reserved.
        </p>
      </div>
    </div>
  </footer>
</div>
```

#### Build Script (Combines Components + Content)

**File**: `scripts/build_pages.py`

```python
#!/usr/bin/env python3
"""
Build final page HTML by combining header + content + footer components.
This ensures consistent header/footer across all pages.
"""

from pathlib import Path

# Load shared components
HEADER = Path('templates/components/header.html').read_text()
FOOTER = Path('templates/components/footer.html').read_text()

# Pages to build
PAGES = [
    ('homepage/home-content.html', 'generated/home.html', None),
    ('test-guides/toefl-content.html', 'generated/toefl.html', 'toefl-schema.json'),
    ('test-guides/ielts-content.html', 'generated/ielts.html', 'ielts-schema.json'),
    ('test-guides/pte-content.html', 'generated/pte.html', 'pte-schema.json'),
    ('test-guides/duolingo-content.html', 'generated/duolingo.html', 'duolingo-schema.json'),
]

def build_page(content_file: str, output_file: str, schema_file: str = None):
    """Combine header + schema + content + footer into final page"""

    # Load page-specific content
    content = Path(f'templates/{content_file}').read_text()

    # Load schema markup if provided
    schema = ''
    if schema_file:
        schema_data = Path(f'templates/schemas/{schema_file}').read_text()
        schema = f'<script type="application/ld+json">\n{schema_data}\n</script>\n\n'

    # Combine components
    full_page = f"{HEADER}\n\n{schema}{content}\n\n{FOOTER}"

    # Write to generated folder
    output_path = Path(f'templates/{output_file}')
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(full_page)

    print(f"✅ Built: {output_file}")

# Build all pages
print("Building pages from components...\n")
for content_file, output_file, schema_file in PAGES:
    build_page(content_file, output_file, schema_file)

print("\n✅ All pages built successfully!")
print("Deploy with: python3 scripts/deploy_pages.py")
```

#### Deployment Workflow

```bash
# Step 1: Make changes to header or footer
vim templates/components/header.html

# Step 2: Rebuild all pages with new header/footer
python3 scripts/build_pages.py

# Step 3: Deploy to WordPress
python3 update_all_pages_nuclear.py
```

**Benefits**:

1. **Single Source of Truth**: Header/footer maintained in one file each
2. **Instant Updates**: Change header once, rebuild, deploy to all pages
3. **Version Control**: Easy to track header/footer changes in git
4. **Consistency Guaranteed**: Impossible to have mismatched headers/footers
5. **Schema Management**: Keep schema markup separate and organized

**Current Implementation Note**:

~~As of v0.6 (October 2025), headers and footers are currently maintained inline in each page template. The component-based approach described above is **recommended for v0.7+** to improve maintainability.~~

**UPDATE - October 9, 2025**: ✅ **Component-based system NOW IMPLEMENTED**

**Actual Implementation**:

1. **Component Files Created**:
   - `templates/_components/header.html` - PRD-compliant navigation with dropdown menus
   - `templates/_components/footer.html` - 4-column footer structure per PRD

2. **Update Scripts Created**:
   - `update_headers_consistent.py` - Finds and replaces headers in all pages
   - `update_footers_consistent.py` - Finds and replaces footers in all pages

3. **Workflow**:
   ```bash
   # 1. Edit component file
   vi templates/_components/header.html

   # 2. Run update script to inject into all pages
   python3 update_headers_consistent.py

   # 3. Deploy to WordPress
   python3 update_all_pages_nuclear.py
   ```

4. **Regex Patterns Used**:
   ```python
   # Header pattern
   HEADER_PATTERN = re.compile(
       r'(?:<!--[^>]*[Hh]eader[^>]*-->\s*)?<header[^>]*testselector-header[^>]*>.*?</header>(?:\s*<!--.*?-->)?(?:\s*<script>.*?</script>)?',
       re.DOTALL
   )

   # Footer pattern
   FOOTER_PATTERN = re.compile(
       r'<footer[^>]*testselector-footer[^>]*>.*?</footer>',
       re.DOTALL
   )
   ```

5. **Benefits Realized**:
   - ✅ Single source of truth for header/footer
   - ✅ One-command update across all 7 pages
   - ✅ Header updated with PRD navigation (dropdowns, mobile menu)
   - ✅ Footer updated with 4-column PRD structure (Test Guides, By Country, Resources, Legal + Social)
   - ✅ Deployed to production October 9, 2025

---

## 6.3 WordPress Quiz Integration (Simplified - NO Plugin)

### Direct Script Inclusion (Recommended Approach)

**WordPress Page/Post Content**:
```html
<!-- Step 1: Add container div -->
<div id="testselector-quiz-container"></div>

<!-- Step 2: Include CSS from CDN -->
<link rel="stylesheet" href="https://cdn.testselector.com/quiz.css">

<!-- Step 3: Include JavaScript component -->
<script src="https://cdn.testselector.com/quiz-app.js"></script>

<!-- Step 4: Initialize quiz -->
<script>
document.addEventListener('DOMContentLoaded', () => {
    new TestSelectorQuiz(
        'testselector-quiz-container',
        'https://api.testselector.com'
    ).init();
});
</script>
```

### Static Assets Structure (CDN)

```
cdn.testselector.com/
├── quiz-app.js           # Main quiz component (30-50 KB)
├── quiz-app.min.js       # Minified production version
├── quiz.css              # Tailwind-based styling (20 KB)
└── quiz.min.css          # Minified CSS
```

**Why No WordPress Plugin**:
1. ✅ Simpler deployment (copy-paste script tag)
2. ✅ Faster updates (update CDN, no plugin updates)
3. ✅ Works with any WordPress theme
4. ✅ No WordPress approval process
5. ✅ CDN delivery for global performance
6. ✅ Version control via CDN URLs

### JavaScript Implementation (quiz-app.js)

```javascript
// Standalone quiz component - No WordPress dependencies
class TestSelectorQuiz {
    constructor(containerId, apiBaseUrl) {
        this.container = document.getElementById(containerId);
        this.apiBase = apiBaseUrl;
        this.sessionId = null;
        this.answers = {};
        this.leadCaptured = false;
    }

    async init() {
        this.showLoading();
        try {
            const data = await this.apiCall('/api/v1/quiz/start', 'POST');
            this.sessionId = data.session_id;
            await this.loadNextQuestion();
        } catch (error) {
            this.showError('Failed to start quiz. Please refresh the page.');
        }
    }

    async loadNextQuestion() {
        const data = await this.apiCall('/api/v1/quiz/question', 'POST', {
            session_id: this.sessionId,
            answers: this.answers
        });

        if (data.is_final) {
            this.showLeadCaptureWall();
        } else {
            this.renderQuestion(data);
        }
    }

    async handleAnswer(questionId, answer) {
        this.answers[questionId] = answer;
        this.showLoading();
        await this.loadNextQuestion();
    }

    showLeadCaptureWall() {
        const html = `
            <div class="lead-capture-modal">
                <div class="modal-content">
                    <h2>You're One Step Away!</h2>
                    <p>Get your personalized test recommendations</p>
                    <form id="lead-form" class="lead-form">
                        <input type="email"
                               name="email"
                               placeholder="Your Email"
                               required
                               class="form-input" />
                        <input type="tel"
                               name="mobile"
                               placeholder="+1 234 567 8900"
                               required
                               class="form-input" />
                        <label class="checkbox-label">
                            <input type="checkbox" name="whatsapp" />
                            <span>Send me updates via WhatsApp</span>
                        </label>
                        <button type="submit" class="cta-button">
                            Show My Recommendations →
                        </button>
                    </form>
                </div>
            </div>
        `;
        this.container.innerHTML = html;

        document.getElementById('lead-form').onsubmit = async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            await this.submitLead(formData);
        };
    }

    async submitLead(formData) {
        this.showLoading();
        try {
            const data = await this.apiCall('/api/v1/quiz/capture-lead', 'POST', {
                session_id: this.sessionId,
                email: formData.get('email'),
                mobile_number: formData.get('mobile'),
                whatsapp_consent: formData.get('whatsapp') === 'on',
                marketing_consent: true
            });

            if (data.allow_results) {
                this.leadCaptured = true;
                await this.showResults();
            }
        } catch (error) {
            this.showError('Failed to submit. Please try again.');
        }
    }

    async showResults() {
        const data = await this.apiCall(`/api/v1/quiz/results/${this.sessionId}`, 'GET');
        this.renderResults(data.recommendations);
    }

    renderResults(recommendations) {
        let html = '<div class="quiz-results">';

        recommendations.forEach((rec, idx) => {
            html += `
                <div class="recommendation-card ${idx === 0 ? 'primary' : 'secondary'}">
                    <div class="test-header">
                        <h3>${rec.test_name}</h3>
                        <span class="confidence-badge">
                            ${(rec.confidence_score * 100).toFixed(0)}% Match
                        </span>
                    </div>

                    <div class="reasons-section">
                        <h4>Why ${rec.test_name}?</h4>
                        <ul class="reasons-list">
                            ${rec.reasons.map(r => `<li>${r}</li>`).join('')}
                        </ul>
                    </div>

                    <div class="partner-courses-section">
                        <h4>Recommended Preparation Courses</h4>
                        ${rec.partner_courses.map(course => `
                            <div class="course-card">
                                <div class="course-header">
                                    <strong>${course.partner_name}</strong>
                                    ${course.discount ? `<span class="discount-badge">${course.discount}</span>` : ''}
                                </div>
                                <h5>${course.course_title}</h5>
                                <div class="course-price">${course.price}</div>
                                <ul class="course-features">
                                    ${course.features.map(f => `<li>✓ ${f}</li>`).join('')}
                                </ul>
                                <a href="${course.tracking_url}"
                                   class="course-cta"
                                   target="_blank"
                                   onclick="this.closest('.quiz-results').dispatchEvent(new CustomEvent('partner-click', {detail: {courseId: ${course.course_id}}}))">
                                    ${course.cta_text} →
                                </a>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
        });

        html += '</div>';
        this.container.innerHTML = html;

        // Track quiz completion
        this.trackEvent('quiz_completed', {
            primary_test: recommendations[0].test_name,
            session_id: this.sessionId
        });
    }

    renderQuestion(questionData) {
        const html = `
            <div class="quiz-question">
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${questionData.progress * 100}%"></div>
                </div>
                <div class="question-content">
                    <h3 class="question-text">${questionData.question_text}</h3>
                    <div class="options-grid">
                        ${questionData.options.map(opt => `
                            <button class="option-button"
                                    data-question="${questionData.question_id}"
                                    data-answer="${opt}">
                                ${opt}
                            </button>
                        `).join('')}
                    </div>
                </div>
            </div>
        `;
        this.container.innerHTML = html;

        // Add click handlers
        document.querySelectorAll('.option-button').forEach(btn => {
            btn.onclick = () => this.handleAnswer(
                btn.dataset.question,
                btn.dataset.answer
            );
        });
    }

    async apiCall(endpoint, method, body = null) {
        const response = await fetch(this.apiBase + endpoint, {
            method,
            headers: {'Content-Type': 'application/json'},
            body: body ? JSON.stringify(body) : null
        });

        if (!response.ok) {
            throw new Error(`API call failed: ${response.status}`);
        }

        return response.json();
    }

    showLoading() {
        this.container.innerHTML = `
            <div class="loading-spinner">
                <div class="spinner"></div>
                <p>Loading...</p>
            </div>
        `;
    }

    showError(message) {
        this.container.innerHTML = `
            <div class="error-message">
                <p>${message}</p>
                <button onclick="location.reload()">Try Again</button>
            </div>
        `;
    }

    trackEvent(eventName, data) {
        // Google Analytics tracking
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, data);
        }

        // Custom tracking pixel
        if (window.testSelectorTracking) {
            window.testSelectorTracking.track(eventName, data);
        }
    }
}

// Auto-initialize if container exists
if (document.getElementById('testselector-quiz-container')) {
    document.addEventListener('DOMContentLoaded', () => {
        new TestSelectorQuiz(
            'testselector-quiz-container',
            'https://api.testselector.com'
        ).init();
    });
}
```

## 7. Partner Integration & Monetization

### Partner Configuration

```python
# Partner commission structures
PARTNER_CONFIG = {
    "galvanize": {
        "name": "Galvanize Test Prep",
        "commission_type": "percentage",
        "commission_rate": 0.25,  # 25%
        "cookie_duration_days": 30,
        "courses": {
            "TOEFL": ["toefl-complete", "toefl-speaking"],
            "IELTS": ["ielts-mastery", "ielts-writing"],
            "GRE": ["gre-comprehensive"]
        }
    },
    "ets": {
        "name": "ETS Official",
        "commission_type": "flat",
        "commission_amount": 10.00,  # $10 per registration
        "cookie_duration_days": 7,
        "services": ["toefl-registration", "gre-registration"]
    }
}
```

### Revenue Optimization Engine

```python
class RevenueOptimizer:
    def select_partner_courses(self, test_type, lead_data):
        """
        Select partner courses that maximize expected revenue
        """
        courses = self.get_available_courses(test_type)
        
        for course in courses:
            # Calculate expected revenue
            conversion_probability = self.predict_conversion(
                course=course,
                lead_score=lead_data['lead_score'],
                goal_type=lead_data['goal_type']
            )
            
            expected_revenue = (
                conversion_probability * 
                course['commission_amount']
            )
            
            course['expected_revenue'] = expected_revenue
        
        # Sort by expected revenue
        sorted_courses = sorted(
            courses, 
            key=lambda x: x['expected_revenue'],
            reverse=True
        )
        
        # Return top 3 for display
        return sorted_courses[:3]
    
    def predict_conversion(self, course, lead_score, goal_type):
        """
        ML model to predict conversion probability
        """
        # Simplified scoring - replace with actual ML model
        base_rate = 0.02  # 2% baseline conversion
        
        # Adjust based on lead score
        lead_multiplier = 1 + (lead_score / 100)
        
        # Adjust based on goal match
        goal_multiplier = 1.5 if course['target_goal'] == goal_type else 1.0
        
        # Adjust based on price point
        price_multiplier = 1.2 if course['price'] < 200 else 0.8
        
        return min(base_rate * lead_multiplier * goal_multiplier * price_multiplier, 0.10)
```

### Click Tracking & Attribution

```python
@app.post("/api/v1/partners/track-click")
async def track_partner_click(click_data: PartnerClickData):
    """
    Track when user clicks partner link
    """
    # Record click in database
    click_id = await db.partner_clicks.insert({
        "lead_id": click_data.lead_id,
        "partner_course_id": click_data.partner_course_id,
        "clicked_at": datetime.now(),
        "ip_address": request.client.host,
        "user_agent": request.headers.get("user-agent")
    })
    
    # Generate tracking URL
    partner_course = await db.partner_courses.get(click_data.partner_course_id)
    tracking_url = generate_tracking_url(
        destination=partner_course.landing_url,
        click_id=click_id,
        lead_id=click_data.lead_id
    )
    
    # Send real-time notification to partner (if configured)
    if partner_course.partner.webhook_url:
        await notify_partner_click(
            webhook_url=partner_course.partner.webhook_url,
            lead_data=await get_lead_data(click_data.lead_id)
        )
    
    return {"tracking_url": tracking_url}
```

## 8. WhatsApp/SMS Integration (via Zoho Campaigns)

### Zoho Campaigns Automation Setup

```python
# Zoho handles messaging automatically based on CRM triggers
class ZohoIntegration:
    """
    Zoho Campaigns workflows triggered by CRM lead creation:
    1. Welcome message (immediate)
    2. Test preparation tips (Day 1)
    3. Galvanize course offer (Day 3)
    4. Follow-up check-in (Day 7)
    """
    
    def configure_zoho_workflow(self):
        # Workflows configured in Zoho Campaigns UI
        # Triggered by lead tags and scoring from CRM
        pass
    
    async def send_whatsapp_sequence(self, lead_data):
        # Message 1: Immediate (Confirmation)
        await self.whatsapp_client.send_template(
            to=lead_data['mobile_number'],
            template="quiz_results_ready",
            params={
                "name": lead_data['email'].split('@')[0],
                "test": lead_data['primary_recommendation']
            }
        )
        
        # Message 2: Day 1 (Study tip)
        await schedule_message(
            delay_hours=24,
            message_type="study_tip",
            recipient=lead_data['mobile_number']
        )
        
        # Message 3: Day 3 (Partner offer)
        await schedule_message(
            delay_hours=72,
            message_type="partner_offer",
            recipient=lead_data['mobile_number'],
            data={"course_id": lead_data['top_partner_course']}
        )
        
        # Message 4: Day 7 (Check-in)
        await schedule_message(
            delay_hours=168,
            message_type="progress_checkin",
            recipient=lead_data['mobile_number']
        )
```

## 9. Data Collection & Management

### Test Provider Data Sources

```yaml
TOEFL:
  Source: ETS Official Website
  URL: https://www.ets.org/toefl
  Data Points:
    - Test formats (iBT, Home Edition, Paper)
    - Pricing by country ($185-$300)
    - Test centers globally
    - Score validity (2 years)
    - Format changes (New pattern January 2025)
  Update Frequency: Weekly

IELTS:
  Sources:
    - British Council
    - IDP IELTS
    - Cambridge Assessment
  Data Points:
    - Academic vs General Training
    - IELTS UKVI for UK immigration
    - Computer vs Paper-based
    - Band scores (0-9)
  Update Frequency: Weekly

PTE Academic:
  Source: Pearson PTE
  Data Points:
    - Score range (10-90)
    - Computer-based only
    - 48-hour results
    - PTE Academic UKVI
  Update Frequency: Monthly

Duolingo English Test:
  Source: Official Website
  Data Points:
    - Online-only format
    - Score range (10-160)
    - 1-hour duration
    - Global pricing ($59)
  Update Frequency: Monthly
```

### Geographic Coverage (15-20 Countries)

```yaml
Tier 1 - Primary Markets:
  - USA: Complete university data, visa requirements
  - UK: IELTS UKVI specific requirements
  - Canada: Express Entry, university data
  - Australia: Skilled migration, student visas
  - Germany: EU Blue Card, university programs

Tier 2 - Growth Markets:
  - Singapore: Employment Pass, universities
  - Japan: Skilled Professional visa
  - Ireland: Critical Skills permit
  - Netherlands: Highly Skilled Migrant
  - France: Talent Passport

Tier 3 - Emerging Markets:
  - UAE: Golden Visa, university campuses
  - South Korea: Points-based immigration
  - Switzerland: Work permits
  - New Zealand: Skilled Migrant
  - Sweden: Work permits
```

### Data Collection Pipeline

```python
# Automated scraping infrastructure
class DataCollector:
    def __init__(self):
        self.scrapers = {
            'toefl': TOEFLScraper(),
            'ielts': IELTSScraper(),
            'universities': UniversityScraper(),
            'immigration': ImmigrationScraper()
        }

    def collect_all(self):
        """Daily automated collection"""
        for scraper in self.scrapers.values():
            data = scraper.collect()
            self.validate(data)
            self.store(data)
```

## Data Normalization Pipeline

### Normalization Strategy
All organization names are normalized for fuzzy matching:
1. Convert to lowercase
2. Remove punctuation (preserve spaces)
3. **Preserve institutional identity** - "University of [City]" patterns kept intact
4. Remove trailing location info (city, state, country) when not part of core name
5. Remove extra whitespace

### Critical Pattern Protection
**Problem**: Initial normalization removed city names indiscriminately
**Solution**: Pattern detection for institutional names:
- Regex: `\b(university|college|institute|school|academy) of [city]$`
- Preserves: "university of toronto", "college of london"
- Removes: "harvard university, cambridge" → "harvard university"

### Data Quality Metrics
| Dataset | Records | Unique Names | Duplicates Found | Quality |
|---------|---------|--------------|------------------|---------|
| Duolingo | 4,018 | 4,012 | 16 | 99.6% |
| PTE | 3,892 | 3,734 | 154 | 95.9% |
| IELTS | 12,608 | 11,192 | 1,413 | 88.8% |

**Duplicate Types:**
- Multi-campus universities (e.g., "Aalborg University" in 2 cities)
- Government agencies (e.g., "British Embassy" in 70 countries)
- Education franchises (e.g., "Abbey College" in 4 UK cities)

### Normalization Implementation

```python
import re
import pandas as pd

def normalize_name(name, city=None, state=None, country=None):
    """
    Normalize organization name while preserving institutional identity.

    Critical: Protects "University of [City]" patterns from over-stripping.
    """
    if pd.isna(name):
        return ''

    # Convert to lowercase
    normalized = str(name).lower().strip()

    # Remove quotes
    normalized = normalized.replace('"', '').replace("'", '')

    # If city is provided and appears at end of name, remove it
    # BUT: Don't remove if it's part of "university of [city]" pattern
    if pd.notna(city) and city:
        city_lower = str(city).lower().strip()
        # Check if name follows "institution of [city]" pattern
        is_of_city_pattern = re.search(
            r'\b(university|college|institute|school|academy) of ' +
            re.escape(city_lower) + r'$',
            normalized
        )

        # Only remove city if NOT part of institution's core name
        if not is_of_city_pattern:
            if normalized.endswith(' ' + city_lower):
                normalized = re.sub(
                    r'[\s\-]' + re.escape(city_lower) + r'$',
                    '',
                    normalized
                )

    # Remove punctuation (except spaces temporarily)
    normalized = re.sub(r'[,\.;:!\?\(\)\[\]\{\}&]', ' ', normalized)

    # Replace multiple spaces with single space
    normalized = re.sub(r'\s+', ' ', normalized)

    # Remove hyphens and replace with space
    normalized = normalized.replace('-', ' ')

    # Remove forward slashes
    normalized = normalized.replace('/', ' ')

    # Remove any remaining special characters
    normalized = re.sub(r'[^a-z0-9\s]', '', normalized)

    # Final whitespace cleanup
    normalized = ' '.join(normalized.split())

    return normalized.strip()
```

### Normalization Scripts
- `stagehand-workflow/normalize_duolingo_names.py` - Duolingo dataset
- `stagehand-workflow/normalize_pte_names.py` - PTE dataset
- `stagehand-workflow/normalize_ielts_names.py` - IELTS dataset
- `stagehand-workflow/analyze_ielts_duplicates.py` - Duplicate analysis tool

### Output Files
- `outputs/cleaned_datasets/duolingo_institutions_normalized.csv` (514K)
- `outputs/cleaned_datasets/pte_institutions_normalized.csv` (365K)
- `outputs/cleaned_datasets/ielts_institutions_normalized.csv` (2.3M)

### Test Format Change Management

```sql
-- Track test format versions (e.g., TOEFL January 2025 changes)
CREATE TABLE test_format_versions (
    id SERIAL PRIMARY KEY,
    test_id INTEGER REFERENCES tests(id),
    version_name VARCHAR(100),
    effective_date DATE,
    end_date DATE,
    format_details JSONB,
    scoring_changes TEXT,
    transition_period_days INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User notifications for format changes
CREATE TABLE format_change_notifications (
    id SERIAL PRIMARY KEY,
    test_id INTEGER REFERENCES tests(id),
    change_date DATE,
    notification_sent BOOLEAN DEFAULT FALSE,
    affected_users INTEGER,
    message_template TEXT
);
```

## 10. Deployment Process

### EC2 Instance Setup

```bash
#!/bin/bash
# Initial EC2 setup script

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo add-apt-repository ppa:deadsnakes/ppa -y
sudo apt install python3.11 python3.11-venv python3.11-dev -y

# Install PostgreSQL client
sudo apt install postgresql-client -y

# Install Nginx
sudo apt install nginx -y

# Install Certbot for SSL
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot

# Create application user
sudo useradd -m -s /bin/bash testselector
sudo usermod -aG sudo testselector

# Setup application directory
sudo mkdir -p /opt/testselector
sudo chown testselector:testselector /opt/testselector

# Setup Python virtual environment
cd /opt/testselector
python3.11 -m venv venv
source venv/bin/activate

# Clone repository
git clone https://github.com/yourusername/testselector-api.git .

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with production values

# Setup systemd service
sudo cp deploy/testselector.service /etc/systemd/system/
sudo systemctl enable testselector
sudo systemctl start testselector

# Configure Nginx
sudo cp deploy/nginx.conf /etc/nginx/sites-available/testselector
sudo ln -s /etc/nginx/sites-available/testselector /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl restart nginx

# Setup SSL
sudo certbot --nginx -d api.testselector.com
```

### Database Setup

```sql
-- Create database and user
CREATE DATABASE testselector_prod;
CREATE USER testselector_app WITH ENCRYPTED PASSWORD 'secure_password_here';
GRANT ALL PRIVILEGES ON DATABASE testselector_prod TO testselector_app;

-- Run migrations
\c testselector_prod;
\i schema.sql
\i initial_data.sql
```

### GitHub Actions CI/CD

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r requirements.txt
          pytest tests/

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to EC2
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.EC2_HOST }}
          username: testselector
          key: ${{ secrets.EC2_SSH_KEY }}
          script: |
            cd /opt/testselector
            git pull origin main
            source venv/bin/activate
            pip install -r requirements.txt
            alembic upgrade head
            sudo systemctl restart testselector
            
            # Run smoke tests
            python scripts/smoke_test.py
```

## 10. Monitoring & Analytics

### Key Metrics Dashboard

```python
# CloudWatch custom metrics
class MetricsCollector:
    def __init__(self):
        self.cloudwatch = boto3.client('cloudwatch')
    
    def track_quiz_metrics(self):
        metrics = [
            {
                'MetricName': 'QuizStarts',
                'Unit': 'Count',
                'Value': await get_daily_quiz_starts()
            },
            {
                'MetricName': 'QuizCompletions',
                'Unit': 'Count',
                'Value': await get_daily_quiz_completions()
            },
            {
                'MetricName': 'LeadCaptureRate',
                'Unit': 'Percent',
                'Value': await calculate_lead_capture_rate()
            },
            {
                'MetricName': 'PartnerClickRate',
                'Unit': 'Percent',
                'Value': await calculate_partner_click_rate()
            },
            {
                'MetricName': 'RevenueGenerated',
                'Unit': 'None',
                'Value': await calculate_daily_revenue()
            }
        ]
        
        self.cloudwatch.put_metric_data(
            Namespace='TestSelector',
            MetricData=metrics
        )
```

### Conversion Funnel Tracking

```sql
-- Daily funnel analysis query
WITH funnel AS (
  SELECT 
    DATE(started_at) as date,
    COUNT(DISTINCT session_id) as quiz_starts,
    COUNT(DISTINCT CASE WHEN completed_at IS NOT NULL THEN session_id END) as quiz_completes,
    COUNT(DISTINCT l.id) as leads_captured,
    COUNT(DISTINCT pc.lead_id) as partner_clicks,
    COUNT(DISTINCT CASE WHEN pc.converted = true THEN pc.lead_id END) as conversions
  FROM quiz_sessions qs
  LEFT JOIN leads l ON qs.id = l.quiz_session_id
  LEFT JOIN partner_clicks pc ON l.id = pc.lead_id
  WHERE started_at >= CURRENT_DATE - INTERVAL '30 days'
  GROUP BY DATE(started_at)
)
SELECT 
  date,
  quiz_starts,
  ROUND(100.0 * quiz_completes / NULLIF(quiz_starts, 0), 2) as completion_rate,
  ROUND(100.0 * leads_captured / NULLIF(quiz_completes, 0), 2) as lead_capture_rate,
  ROUND(100.0 * partner_clicks / NULLIF(leads_captured, 0), 2) as click_rate,
  ROUND(100.0 * conversions / NULLIF(partner_clicks, 0), 2) as conversion_rate
FROM funnel
ORDER BY date DESC;
```

### CloudWatch Alarms

```python
# Critical business metrics alarms
alarms = [
    {
        "name": "LowQuizCompletionRate",
        "metric": "QuizCompletionRate",
        "threshold": 50,  # Alert if drops below 50%
        "comparison": "LessThanThreshold"
    },
    {
        "name": "LowLeadCaptureRate",
        "metric": "LeadCaptureRate",
        "threshold": 90,  # Alert if drops below 90%
        "comparison": "LessThanThreshold"
    },
    {
        "name": "HighAPILatency",
        "metric": "APILatency",
        "threshold": 1000,  # Alert if API response > 1 second
        "comparison": "GreaterThanThreshold"
    },
    {
        "name": "DatabaseConnectionPoolExhaustion",
        "metric": "DatabaseConnections",
        "threshold": 90,  # Alert if > 90% of pool used
        "comparison": "GreaterThanThreshold"
    }
]
```

## 11. Security & Compliance

### Data Protection

```python
# GDPR/CCPA Compliance
class PrivacyCompliance:
    async def handle_data_request(self, email: str, request_type: str):
        """
        Handle GDPR/CCPA data requests
        """
        if request_type == "export":
            # Export all user data
            data = await self.collect_user_data(email)
            return self.format_data_export(data)
            
        elif request_type == "delete":
            # Delete user data (with audit trail)
            await self.anonymize_user_data(email)
            await self.log_deletion_request(email)
            return {"status": "deleted"}
            
    async def anonymize_user_data(self, email: str):
        """
        Anonymize rather than delete for analytics continuity
        """
        await db.execute("""
            UPDATE leads 
            SET email = 'deleted@example.com',
                mobile_number = '+00000000000',
                anonymized_at = NOW()
            WHERE email = %s
        """, [email])
```

### API Security

```python
from slowapi import Limiter

# Rate limiting configuration
limiter = Limiter(
    key_func=lambda: get_remote_address(),
    default_limits=["100 per minute"]
)

# Input validation
from pydantic import BaseModel, EmailStr, validator

class LeadCaptureRequest(BaseModel):
    session_id: str
    email: EmailStr
    mobile_number: str
    whatsapp_consent: bool = False
    marketing_consent: bool = True
    
    @validator('mobile_number')
    def validate_mobile(cls, v):
        # E.164 format validation
        import phonenumbers
        try:
            parsed = phonenumbers.parse(v, None)
            if not phonenumbers.is_valid_number(parsed):
                raise ValueError('Invalid mobile number')
            return phonenumbers.format_number(
                parsed, 
                phonenumbers.PhoneNumberFormat.E164
            )
        except:
            raise ValueError('Invalid mobile number format')
```

## Implementation Timeline

### Version-Based Implementation Plan

#### v0.5 Prototype (✅ COMPLETE)
- EC2 t3a.nano deployed (18.136.193.4)
- Basic quiz with 7 steps
- WordPress plugin created
- Mock recommendations
- SQLite database (temporary)

#### v1.0 Production MVP (🚧 CURRENT - 1-2 weeks)
**Week 1: Core Infrastructure**
- Day 1-2: Set up PostgreSQL on RDS, migrate from SQLite
- Day 3: Implement MANDATORY lead capture wall (blocks results)
- Day 4-5: Collect real test data for TOEFL (2026 changes), IELTS, PTE

**Week 2: Use Cases & Launch**
- Day 1-2: Implement 3 flows (study abroad, immigration, professional)
- Day 3: Add hardcoded Galvanize courses (sister company)
- Day 4: Integrate Zoho Forms for lead capture
- Day 5: Deploy to production and test

#### v1.5 Lead Quality Enhancement (Week 3)
- Zoho CRM integration with lead scoring
- Email marketing automation setup
- WhatsApp opt-in collection
- A/B testing framework

#### v2.0 Full Partner Integration (Month 2)
- Dynamic Galvanize API
- Commission tracking system
- WhatsApp/SMS campaigns
- Advanced analytics dashboard

#### v3.0 Scale & Optimize (Month 3+)
- Machine learning recommendations
- Multi-language support
- Advanced SEO strategy
- Multiple partner onboarding

## 10. Data Collection Strategy

### Test Data Requirements

#### TOEFL Data Collection
- **Source**: ETS official website
- **Key Data**: 
  - New format changes (January 2026)
  - Score requirements by university
  - Test center locations
  - Pricing by country ($185-$300)
- **Update Frequency**: Weekly

#### IELTS Data Collection
- **Sources**: British Council, IDP, Cambridge
- **Key Data**:
  - Academic vs General Training requirements
  - IELTS UKVI for UK immigration
  - Band score requirements by institution
  - Computer vs Paper availability
- **Update Frequency**: Weekly

#### Immigration Requirements (Priority Countries)
1. **USA**: USCIS requirements, university I-20 requirements
2. **UK**: UKVI approved tests, point-based system
3. **Canada**: Express Entry CLB levels, Provincial Nominee Programs
4. **Australia**: Department of Home Affairs requirements

#### University Requirements (Top 50)
- Minimum scores by program (undergraduate/graduate)
- Department-specific requirements
- Conditional admission thresholds
- Test waivers and exceptions

#### Professional Certification Requirements
- **Healthcare**: OET vs IELTS for medical professionals
- **Engineering**: Professional body requirements
- **Teaching**: State certification requirements
- **Finance**: Industry-specific English requirements

### Data Storage Schema
```sql
-- Test requirements by purpose
CREATE TABLE test_requirements (
  id SERIAL PRIMARY KEY,
  country VARCHAR(50),
  purpose VARCHAR(50), -- 'education', 'immigration', 'professional'
  test_name VARCHAR(50),
  minimum_score VARCHAR(50),
  notes TEXT,
  last_updated TIMESTAMP
);

-- University requirements
CREATE TABLE university_requirements (
  id SERIAL PRIMARY KEY,
  university_name VARCHAR(255),
  country VARCHAR(50),
  program_level VARCHAR(50), -- 'undergraduate', 'graduate', 'phd'
  toefl_minimum INTEGER,
  ielts_minimum DECIMAL(2,1),
  accepts_duolingo BOOLEAN,
  last_verified TIMESTAMP
);
```

## Conclusion

This technical implementation provides a robust, scalable foundation for TestSelector.com that prioritizes lead generation and partner monetization while maintaining excellent user experience. The architecture is designed to handle significant traffic growth while keeping infrastructure costs minimal, and can be successfully deployed within the 4-week timeline using the team's existing WordPress and Python expertise.

Key success factors:
- Mandatory lead capture maximizes conversion rates
- Partner integration in results drives immediate revenue
- Budget-conscious AWS architecture scales efficiently
- WhatsApp/SMS enables multi-channel engagement
- Comprehensive monitoring ensures optimal performance
- Real-time data collection for test requirements