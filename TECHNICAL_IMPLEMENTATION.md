# TestSelector.com Technical Implementation Document

## Executive Summary

TestSelector.com is a lead generation platform that captures high-intent users through an intelligent quiz system, requiring email and mobile number before revealing personalized English test recommendations with integrated partner course offerings. The system is designed to handle 500,000+ monthly visitors while generating 10,000+ qualified leads per month on a budget-conscious AWS infrastructure (~$90/month).

**Key Technical Differentiators:**
- Mandatory lead capture wall before results (95%+ capture rate)
- Partner course integration directly in results for immediate monetization
- WhatsApp/SMS follow-up capability for enhanced engagement
- Budget-optimized AWS architecture with auto-scaling capability
- 4-week development timeline with existing team expertise

## 1. System Architecture Overview

### High-Level Architecture

```
User Journey Flow:
[SEO Content] → [Quiz Start] → [8 Questions] → [Lead Wall] → [Results + Partners]
     ↓              ↓              ↓               ↓              ↓
WordPress      FastAPI API    Session/Redis   Lead Capture   Monetization

Infrastructure Layer:
[CloudFront CDN] → [ALB] → [EC2 (FastAPI)] → [RDS PostgreSQL]
                              ↓                    ↓
                         [ElastiCache Redis]   [S3 Backups]
```

### Component Responsibilities

**WordPress (Hostinger)**
- SEO-optimized content pages for organic traffic
- Quiz embedding via custom plugin
- Blog and resource content management
- Landing pages for paid campaigns

**FastAPI Backend (AWS EC2)**
- Quiz logic engine with adaptive questioning
- Session management and quiz flow
- Recommendation algorithm
- Galvanize course matching
- API endpoints for quiz interactions

**Zoho Ecosystem**
- **Zoho Forms**: Lead capture with validation
- **Zoho CRM**: Lead management and scoring
- **Zoho Campaigns**: WhatsApp/SMS automation
- **Zoho Analytics**: Conversion tracking

**Data Layer (AWS RDS + ElastiCache)**
- PostgreSQL for persistent data (leads, requirements, partner data)
- Redis for session management and caching
- S3 for backups and static assets

### Critical User Flow

1. **Discovery**: User finds site via SEO/ads
2. **Engagement**: Starts quiz (no registration required)
3. **Completion**: Answers 7-10 adaptive questions
4. **Lead Capture**: MUST provide email + mobile to see results
5. **Monetization**: Views recommendations with partner course CTAs
6. **Conversion**: Clicks partner links (tracked for commission)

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

## 3. Unified Database Schema Design

### Schema Overview

The TestSelector.com database uses a **normalized relational schema** with PostgreSQL to support the recommendation engine. The core design uses a **many-to-many relationship** between organizations and tests via the `org_test_acceptance` bridge table, enabling accurate matching of institutions to their accepted tests.

**Key Architectural Decisions**:
- **PostgreSQL 15+** for ACID compliance and JSONB support
- **Many-to-many relationships** for organization-test acceptance
- **Canonical organization table** merging data from 4 test providers (TOEFL, IELTS, PTE, Duolingo)
- **JSONB fields** for flexible metadata storage
- **Separate tables** for qualitative test criteria and visa rules

### Core Tables Structure

```sql
-- 1. Organizations (Canonical Institution Database)
-- Merged from TOEFL (14,749), IELTS, PTE, Duolingo (4,018) datasets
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

CREATE INDEX idx_organizations_country ON organizations(country);
CREATE INDEX idx_organizations_type ON organizations(org_type);
CREATE INDEX idx_organizations_canonical_name ON organizations USING gin(to_tsvector('english', canonical_name));

-- 2. Tests (Test Metadata)
CREATE TABLE tests (
  test_id SERIAL PRIMARY KEY,
  test_name VARCHAR(50) UNIQUE NOT NULL,  -- 'TOEFL iBT', 'IELTS Academic', 'PTE Academic', 'Duolingo English Test'
  test_category VARCHAR(50),  -- 'academic', 'general', 'professional'
  delivery_modes JSONB,  -- ['computer', 'paper', 'online_proctored']
  cost_by_country JSONB,  -- {'USA': 195, 'India': 185, 'UK': 200}
  turnaround_time_days INTEGER,  -- Days to receive results
  validity_years INTEGER DEFAULT 2,
  score_range JSONB,  -- {'min': 0, 'max': 120} or {'min': 0, 'max': 9}
  official_website VARCHAR(500),
  description TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- 3. Organization-Test Acceptance (Many-to-Many Bridge Table)
-- Links organizations to tests they accept
CREATE TABLE org_test_acceptance (
  acceptance_id SERIAL PRIMARY KEY,
  org_id INTEGER NOT NULL REFERENCES organizations(org_id) ON DELETE CASCADE,
  test_id INTEGER NOT NULL REFERENCES tests(test_id) ON DELETE CASCADE,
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

CREATE INDEX idx_org_test_acceptance_org ON org_test_acceptance(org_id);
CREATE INDEX idx_org_test_acceptance_test ON org_test_acceptance(test_id);

-- 4. Test Criteria (Qualitative Test Properties)
-- One-to-one with tests table
CREATE TABLE test_criteria (
  criteria_id SERIAL PRIMARY KEY,
  test_id INTEGER UNIQUE NOT NULL REFERENCES tests(test_id) ON DELETE CASCADE,
  difficulty_level DECIMAL(3,2),  -- 0.00-1.00 (normalized difficulty)
  suitability_scores JSONB,  -- {'academic': 0.95, 'immigration': 0.80, 'professional': 0.60}
  speaking_mode VARCHAR(50),  -- 'human_examiner', 'ai_recorded', 'video_interview'
  test_duration_minutes INTEGER,
  preparation_time_recommended_hours INTEGER,
  ai_scoring BOOLEAN DEFAULT false,
  same_day_results BOOLEAN DEFAULT false,
  created_at TIMESTAMP DEFAULT NOW()
);

-- 5. Visa Rules (Immigration Eligibility)
CREATE TABLE visa_rules (
  rule_id SERIAL PRIMARY KEY,
  country VARCHAR(100) NOT NULL,
  visa_type VARCHAR(100) NOT NULL,  -- 'Skilled Worker', 'Student Visa', 'Express Entry'
  accepted_tests JSONB,  -- [1, 2, 4] (test_ids)
  minimum_scores JSONB,  -- {'IELTS': {'overall': 6.5}, 'TOEFL': {'overall': 90}}
  point_values JSONB,  -- Points awarded for different score bands
  special_requirements TEXT,
  effective_date DATE,
  expiration_date DATE,
  source_url VARCHAR(500),
  created_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(country, visa_type)
);

CREATE INDEX idx_visa_rules_country ON visa_rules(country);

-- 6. User Profiles (Quiz Data Capture)
CREATE TABLE user_profiles (
  profile_id SERIAL PRIMARY KEY,
  quiz_session_id UUID UNIQUE NOT NULL,
  lead_id INTEGER REFERENCES leads(id),  -- Links to existing leads table
  goal_type VARCHAR(50),  -- 'education', 'immigration', 'professional'
  destination_country VARCHAR(100),
  timeline_months INTEGER,
  budget_usd INTEGER,
  english_level VARCHAR(20),  -- 'beginner', 'intermediate', 'advanced'
  preferences JSONB,  -- {'format': 'computer', 'speed': 'fast_results', 'difficulty': 'moderate'}
  target_institutions JSONB,  -- [org_id, org_id, ...] if user specified
  created_at TIMESTAMP DEFAULT NOW()
);

-- 7. Recommendations (Results & Analytics)
CREATE TABLE recommendations (
  recommendation_id SERIAL PRIMARY KEY,
  profile_id INTEGER REFERENCES user_profiles(profile_id),
  ranked_tests JSONB,  -- [{'test_id': 1, 'rank': 1, 'score': 0.92}, {'test_id': 2, 'rank': 2, 'score': 0.85}]
  confidence_scores JSONB,  -- Confidence per test recommendation
  rationale JSONB,  -- Explanation for each test recommendation
  institutions_matched INTEGER,  -- Count of institutions accepting recommended test
  partner_courses_shown JSONB,  -- IDs of partner courses displayed
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_recommendations_profile ON recommendations(profile_id);

-- 8. Integration Partners (CRM & Analytics)
CREATE TABLE integration_partners (
  partner_id SERIAL PRIMARY KEY,
  partner_name VARCHAR(100) NOT NULL,  -- 'Galvanize', 'ETS', 'British Council'
  partner_type VARCHAR(50),  -- 'test_prep', 'test_provider', 'university_placement'
  api_endpoint VARCHAR(500),
  api_key_encrypted TEXT,
  commission_structure JSONB,  -- {'type': 'percentage', 'rate': 0.25} or {'type': 'flat', 'amount': 10}
  courses JSONB,  -- Course offerings with pricing and features
  is_active BOOLEAN DEFAULT true,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Supporting Tables (Existing)
-- quiz_sessions, leads, partner_clicks remain unchanged
-- These tables support the lead capture and conversion tracking workflow
```

### Indexing Strategy

```sql
-- Performance-critical indexes for unified schema
CREATE INDEX idx_organizations_country ON organizations(country);
CREATE INDEX idx_organizations_type ON organizations(org_type);
CREATE INDEX idx_organizations_canonical_name ON organizations USING gin(to_tsvector('english', canonical_name));
CREATE INDEX idx_org_test_acceptance_org ON org_test_acceptance(org_id);
CREATE INDEX idx_org_test_acceptance_test ON org_test_acceptance(test_id);
CREATE INDEX idx_visa_rules_country ON visa_rules(country);
CREATE INDEX idx_recommendations_profile ON recommendations(profile_id);

-- Legacy indexes (for existing lead capture workflow)
CREATE INDEX idx_leads_email ON leads(email);
CREATE INDEX idx_leads_created ON leads(created_at DESC);
CREATE INDEX idx_quiz_sessions_completed ON quiz_sessions(completed_at);
CREATE INDEX idx_partner_clicks_lead ON partner_clicks(lead_id);
```

### ETL Pipeline for Data Unification

The database is populated via an ETL (Extract-Transform-Load) pipeline that merges institution data from 4 test providers into the canonical `organizations` and `org_test_acceptance` tables.

**ETL Pipeline Stages:**

```python
# Stage 1: Extract - Load raw scraped data
def load_raw_datasets():
    """
    Load institution data from 4 test providers (ALL COMPLETED ✅)
    Sources:
    - TOEFL: outputs/toefl_di_programs_fy26_successful.csv (14,749 records)
    - IELTS: outputs/ielts_orgs_canonical.csv (12,608 records)
    - Duolingo: outputs/duolingo_orgs_canonical.csv (4,018 records)
    - PTE: outputs/pte_organizations.csv (3,894 records)
    Total: 35,269 raw records
    """
    datasets = {
        'toefl': pd.read_csv('outputs/toefl_di_programs_fy26_successful.csv'),
        'ielts': pd.read_csv('outputs/ielts_orgs_canonical.csv'),
        'duolingo': pd.read_csv('outputs/duolingo_orgs_canonical.csv'),
        'pte': pd.read_csv('outputs/pte_organizations.csv')
    }

    logger.info(f"Loaded datasets:")
    logger.info(f"  TOEFL: {len(datasets['toefl'])} records")
    logger.info(f"  IELTS: {len(datasets['ielts'])} records")
    logger.info(f"  Duolingo: {len(datasets['duolingo'])} records")
    logger.info(f"  PTE: {len(datasets['pte'])} records")
    logger.info(f"  Total: {sum(len(df) for df in datasets.values())} records")

    return datasets

# Stage 2: Transform - Fuzzy match and deduplicate
def merge_institution_names(datasets):
    """
    Use fuzzy matching to identify same institutions across datasets
    Techniques:
    - Levenshtein distance for name similarity
    - Country-based grouping to reduce false matches
    - Manual review for ambiguous cases (e.g., "MIT" vs "Manipal Institute of Technology")

    Output: Canonical organization list with source mappings
    """
    from fuzzywuzzy import fuzz

    # Group by country first
    all_institutions = []
    for source, df in datasets.items():
        for _, row in df.iterrows():
            all_institutions.append({
                'source': source,
                'raw_name': row['organisation_name'],
                'country': row.get('country', row.get('location_text'))
            })

    # Fuzzy match within same country
    canonical_orgs = fuzzy_deduplicate(all_institutions, threshold=85)
    return canonical_orgs

# Stage 3: Load - Populate organizations table
def populate_organizations_table(canonical_orgs):
    """
    Insert deduplicated organizations into database
    """
    for org in canonical_orgs:
        db.execute("""
            INSERT INTO organizations (
                canonical_name, country, data_sources, raw_names, org_type
            ) VALUES (%s, %s, %s, %s, %s)
        """, [
            org['canonical_name'],
            org['country'],
            json.dumps(org['sources']),  # {'toefl': true, 'duolingo': true}
            json.dumps(org['raw_names']),  # {'toefl': 'Stanford Univ', 'duolingo': 'Stanford University'}
            infer_org_type(org['canonical_name'])
        ])

# Stage 4: Populate org_test_acceptance bridge table
def populate_test_acceptance():
    """
    Create many-to-many relationships
    If institution appears in TOEFL dataset → accepts TOEFL
    If institution appears in IELTS dataset → accepts IELTS
    """
    for org_id, sources in org_source_mappings.items():
        for test_source in sources:
            test_id = get_test_id(test_source)  # TOEFL → 1, IELTS → 2, etc.
            db.execute("""
                INSERT INTO org_test_acceptance (org_id, test_id, acceptance_status)
                VALUES (%s, %s, 'accepted')
            """, [org_id, test_id])

# Stage 5: Populate test metadata
def populate_test_metadata():
    """
    Insert 4 major tests with metadata
    """
    tests = [
        {
            'name': 'TOEFL iBT',
            'category': 'academic',
            'delivery_modes': ['computer', 'online_proctored'],
            'cost_by_country': {'USA': 195, 'India': 185, 'global': 195},
            'turnaround_days': 6,
            'score_range': {'min': 0, 'max': 120}
        },
        {
            'name': 'IELTS Academic',
            'category': 'academic',
            'delivery_modes': ['computer', 'paper'],
            'cost_by_country': {'USA': 245, 'India': 225, 'UK': 200},
            'turnaround_days': 13,
            'score_range': {'min': 0, 'max': 9}
        },
        # ... PTE, Duolingo
    ]
    for test in tests:
        db.insert_test(test)

# Stage 6: Validation and quality checks
def validate_etl_results():
    """
    Ensure data quality after ETL
    """
    checks = [
        ('organizations count', 'SELECT COUNT(*) FROM organizations'),
        ('acceptance relationships', 'SELECT COUNT(*) FROM org_test_acceptance'),
        ('orphaned records', 'SELECT COUNT(*) FROM org_test_acceptance WHERE org_id NOT IN (SELECT org_id FROM organizations)'),
        ('coverage check', 'SELECT test_id, COUNT(*) FROM org_test_acceptance GROUP BY test_id')
    ]
    run_quality_checks(checks)
```

**ETL Output Metrics**:
- **Total raw records**: 35,269 (TOEFL 14,749 + IELTS 12,608 + Duolingo 4,018 + PTE 3,894)
- **Expected unique organizations**: ~25,000-28,000 (after deduplication via fuzzy matching)
- **Expected acceptance relationships**: ~35,000+ (each org accepts 1-4 tests on average)
- **TOEFL coverage**: 14,749 institutions
- **IELTS coverage**: 12,608 organizations (Education, Employer, Government)
- **Duolingo coverage**: 4,018 institutions
- **PTE coverage**: 3,894 institutions

## 4. API Design & Endpoints

### Quiz Flow APIs

```python
# 1. Start Quiz
POST /api/v1/quiz/start
Response: {
  "session_id": "uuid-here",
  "first_question": {
    "id": 1,
    "text": "What is your primary goal?",
    "options": ["Study Abroad", "Immigration", "Professional"]
  }
}

# 2. Submit Answer
POST /api/v1/quiz/answer
Body: {
  "session_id": "uuid-here",
  "question_id": 1,
  "answer": "Study Abroad"
}
Response: {
  "next_question": {...} or null,
  "progress": 0.75
}

# 3. Lead Capture (MANDATORY before results)
POST /api/v1/quiz/capture-lead
Body: {
  "session_id": "uuid-here",
  "email": "user@example.com",
  "mobile_number": "+919876543210",
  "whatsapp_consent": true,
  "marketing_consent": true
}
Response: {
  "lead_id": 12345,
  "status": "captured"
}

# 4. Get Results (only after lead capture)
GET /api/v1/quiz/results/{session_id}
Response: {
  "recommendations": [
    {
      "test": "IELTS Academic",
      "confidence": 0.92,
      "reasons": ["Accepted by all UK universities", ...],
      "partner_courses": [
        {
          "id": 101,
          "partner": "Galvanize",
          "course_name": "IELTS Mastery Program",
          "price": "$499",
          "discount": "20% OFF",
          "cta_text": "Start Free Trial",
          "tracking_url": "https://testselector.com/go/galvanize-ielts-101"
        }
      ]
    }
  ]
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

### Recommendation Algorithm Using Unified Schema

The recommendation engine queries the unified database schema to generate personalized test recommendations based on user profile data and institutional acceptance patterns.

```python
def generate_recommendations(user_profile: UserProfile) -> List[TestRecommendation]:
    """
    Generate test recommendations using unified database schema

    Scoring Algorithm (Composite Score from 6 factors):
    1. Coverage Score (40%): Percentage of target institutions accepting test
    2. Eligibility Score (25%): Immigration point optimization
    3. Speed Score (15%): Results turnaround vs timeline
    4. Cost Score (10%): Test fees vs budget
    5. Difficulty Score (5%): Test difficulty vs English level
    6. Format Score (5%): Match between test format and preference
    """

    # Stage 1: Fetch user's target institutions
    target_orgs = get_target_institutions(
        country=user_profile.destination_country,
        goal_type=user_profile.goal_type
    )

    # Stage 2: Calculate Coverage Score for each test
    test_scores = {}
    for test in get_all_tests():
        # Query org_test_acceptance bridge table
        institutions_accepting = db.execute("""
            SELECT COUNT(DISTINCT ota.org_id)
            FROM org_test_acceptance ota
            JOIN organizations o ON ota.org_id = o.org_id
            WHERE ota.test_id = %s
              AND o.country = %s
              AND o.org_type = 'university'
        """, [test.test_id, user_profile.destination_country])

        coverage_score = institutions_accepting / len(target_orgs) if target_orgs else 0

        # Stage 3: Calculate Eligibility Score (visa/immigration)
        eligibility_score = calculate_eligibility_score(
            test_id=test.test_id,
            country=user_profile.destination_country,
            goal_type=user_profile.goal_type
        )

        # Stage 4: Calculate Speed Score
        test_criteria = get_test_criteria(test.test_id)
        speed_score = calculate_speed_score(
            turnaround_days=test.turnaround_time_days,
            timeline_months=user_profile.timeline_months
        )

        # Stage 5: Calculate Cost Score
        test_cost = test.cost_by_country.get(user_profile.destination_country, test.cost_by_country.get('global'))
        cost_score = calculate_cost_score(test_cost, user_profile.budget_usd)

        # Stage 6: Calculate Difficulty Score
        difficulty_score = calculate_difficulty_score(
            test_difficulty=test_criteria.difficulty_level,
            user_english_level=user_profile.english_level
        )

        # Stage 7: Calculate Format Score
        format_score = calculate_format_score(
            delivery_modes=test.delivery_modes,
            user_preference=user_profile.preferences.get('format')
        )

        # Composite Score (weighted average)
        composite_score = (
            0.40 * coverage_score +
            0.25 * eligibility_score +
            0.15 * speed_score +
            0.10 * cost_score +
            0.05 * difficulty_score +
            0.05 * format_score
        )

        test_scores[test] = {
            'composite_score': composite_score,
            'coverage_score': coverage_score,
            'institutions_matched': institutions_accepting,
            'breakdown': {
                'coverage': coverage_score,
                'eligibility': eligibility_score,
                'speed': speed_score,
                'cost': cost_score,
                'difficulty': difficulty_score,
                'format': format_score
            }
        }

    # Stage 8: Rank tests by composite score
    ranked_tests = sorted(
        test_scores.items(),
        key=lambda x: x[1]['composite_score'],
        reverse=True
    )

    # Stage 9: Generate rationale for top 2 tests
    recommendations = []
    for test, scores in ranked_tests[:2]:
        rationale = generate_rationale(
            test=test,
            scores=scores,
            user_profile=user_profile
        )

        # Stage 10: Find matching partner courses
        partner_courses = find_partner_courses(
            test_id=test.test_id,
            budget=user_profile.budget_usd,
            timeline=user_profile.timeline_months
        )

        recommendations.append({
            'test': test,
            'confidence': scores['composite_score'],
            'institutions_matched': scores['institutions_matched'],
            'rationale': rationale,
            'score_breakdown': scores['breakdown'],
            'partner_courses': optimize_partner_selection(partner_courses, max_courses=3)
        })

    return recommendations


def calculate_eligibility_score(test_id: int, country: str, goal_type: str) -> float:
    """
    Calculate eligibility score based on visa rules
    """
    if goal_type != 'immigration':
        return 0.5  # Neutral score for non-immigration goals

    # Query visa_rules table
    visa_rules = db.execute("""
        SELECT accepted_tests, point_values
        FROM visa_rules
        WHERE country = %s
          AND visa_type LIKE %s
    """, [country, f'%{goal_type}%'])

    if not visa_rules:
        return 0.5  # No specific rules found

    # Check if test is in accepted list
    if test_id in visa_rules.accepted_tests:
        # Higher score if test awards more points
        point_value = visa_rules.point_values.get(str(test_id), 0)
        max_points = max(visa_rules.point_values.values())
        return 0.5 + (0.5 * (point_value / max_points))  # 0.5-1.0 range

    return 0.0  # Test not accepted for this visa type


def generate_rationale(test, scores, user_profile) -> List[str]:
    """
    Generate transparent explanation for recommendation
    """
    rationale = []

    # Coverage reason
    if scores['coverage_score'] > 0.7:
        rationale.append(
            f"Accepted by {scores['institutions_matched']} universities in {user_profile.destination_country}"
        )

    # Eligibility reason
    if scores['breakdown']['eligibility'] > 0.7 and user_profile.goal_type == 'immigration':
        rationale.append(
            f"Preferred for {user_profile.destination_country} immigration applications"
        )

    # Speed reason
    if scores['breakdown']['speed'] > 0.7:
        rationale.append(
            f"Results available in {test.turnaround_time_days} days - fits your {user_profile.timeline_months}-month timeline"
        )

    # Cost reason
    if scores['breakdown']['cost'] > 0.7:
        rationale.append(
            f"Within your budget at ${test.cost_by_country.get(user_profile.destination_country, 'N/A')}"
        )

    return rationale


def optimize_partner_selection(courses: List[PartnerCourse], max_courses: int = 3) -> List[PartnerCourse]:
    """
    Balance relevance with commission rate for revenue optimization
    """
    for course in courses:
        # Calculate combined score
        relevance_weight = 0.6
        commission_weight = 0.4

        course['optimization_score'] = (
            relevance_weight * course.get('relevance_score', 0.5) +
            commission_weight * (course.get('commission_rate', 0) / 0.3)  # Normalize to 0-1
        )

    # Sort by optimization score and return top courses
    return sorted(
        courses,
        key=lambda x: x['optimization_score'],
        reverse=True
    )[:max_courses]
```

## 6. WordPress Integration

### Custom Plugin Structure

```
testselector-quiz/
├── testselector-quiz.php       # Main plugin file
├── includes/
│   ├── class-api-client.php   # FastAPI communication
│   ├── class-quiz-handler.php # Quiz logic
│   ├── class-lead-handler.php # Lead capture
│   └── class-shortcode.php    # [testselector_quiz] implementation
├── assets/
│   ├── css/
│   │   ├── quiz.css          # Quiz styling
│   │   └── modal.css         # Lead capture modal
│   ├── js/
│   │   ├── quiz.js           # Quiz interactions
│   │   ├── lead-capture.js   # Lead wall logic
│   │   └── analytics.js      # Tracking
│   └── images/
│       └── partner-logos/    # Partner branding
└── templates/
    ├── quiz-container.html    # Quiz wrapper
    ├── lead-modal.html        # Lead capture form
    └── results.html           # Results with partners
```

### Shortcode Implementation

```php
// Main shortcode function
function testselector_quiz_shortcode($atts) {
    $atts = shortcode_atts([
        'purpose' => 'all',  // Can pre-select: education, immigration, professional
        'country' => '',     // Can pre-filter by country
        'style' => 'default' // Can customize appearance
    ], $atts);

    // Enqueue scripts and styles
    wp_enqueue_script('testselector-quiz-js');
    wp_enqueue_style('testselector-quiz-css');

    // Pass API endpoint to JavaScript
    wp_localize_script('testselector-quiz-js', 'testselector_api', [
        'endpoint' => get_option('testselector_api_endpoint'),
        'nonce' => wp_create_nonce('testselector_quiz')
    ]);

    // Return quiz container
    return '<div id="testselector-quiz"
                 data-purpose="' . esc_attr($atts['purpose']) . '"
                 data-country="' . esc_attr($atts['country']) . '">
                <div class="quiz-loading">Loading your personalized quiz...</div>
            </div>';
}
add_shortcode('testselector_quiz', 'testselector_quiz_shortcode');
```

### AJAX Communication Flow

```javascript
// quiz.js - Main quiz handler
class TestSelectorQuiz {
    constructor(container) {
        this.container = container;
        this.sessionId = null;
        this.currentQuestion = null;
        this.answers = {};
        this.leadCaptured = false;
    }

    async startQuiz() {
        const response = await fetch(`${API_BASE}/quiz/start`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });

        const data = await response.json();
        this.sessionId = data.session_id;
        this.displayQuestion(data.first_question);
    }

    async submitAnswer(answer) {
        const response = await fetch(`${API_BASE}/quiz/answer`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: this.sessionId,
                question_id: this.currentQuestion.id,
                answer: answer
            })
        });

        const data = await response.json();

        if (data.next_question) {
            this.displayQuestion(data.next_question);
        } else {
            // No more questions - show lead capture
            this.showLeadCaptureWall();
        }
    }

    async captureLead(formData) {
        const response = await fetch(`${API_BASE}/quiz/capture-lead`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                session_id: this.sessionId,
                ...formData
            })
        });

        if (response.ok) {
            this.leadCaptured = true;
            this.showResults();
        }
    }

    async showResults() {
        const response = await fetch(`${API_BASE}/quiz/results/${this.sessionId}`);
        const data = await response.json();

        // Display recommendations with partner courses
        this.displayRecommendations(data.recommendations);

        // Track completion event
        this.trackEvent('quiz_completed', {
            primary_test: data.recommendations[0].test
        });
    }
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

### Data Collection Pipeline (EXPANDED ✅)

```python
# scripts/duolingo_scrape_accepting_institutions.py - PRODUCTION READY
class DuolingoScraper:
    """
    Production web scraper for Duolingo English Test accepting institutions

    COMPLETED: October 2025
    - 4,018 unique institutions extracted
    - 100% success rate (all 403 pages scraped)
    - Playwright-based with pagination handling
    - Rate limiting: 2-4 second delays between page clicks
    - Output: JSONL and CSV files with deduplication
    - Execution Time: 44.8 minutes for full scrape
    """
    BASE_URL = "https://englishtest.duolingo.com/test_takers/accepting_institutions"
    DELAY_MIN = 2
    DELAY_MAX = 4

    def __init__(self, pilot_mode=False, pilot_scrolls=10, manual_selectors=None):
        self.crawl_run_id = str(uuid.uuid4())
        self.seen_institutions = set()
        self.manual_selectors = manual_selectors or {
            'card': 'div._2uvgE',
            'name': 'h3._2PQ62',
            'location': 'p.MXncZ'
        }

    def click_next_page(self):
        """
        Click pagination button to load next page
        - 403 total pages
        - Right arrow SVG detection
        - Automatic wait after click
        """
        # Implementation in scripts/duolingo_scrape_accepting_institutions.py
        pass

# stagehand-workflow/ets_scraper.py - PRODUCTION READY
class TOEFLScraper:
    """
    Production web scraper for ETS TOEFL destination search

    COMPLETED: October 2025
    - 15,147 records processed across 16 batches
    - 97.4% success rate (14,749 validated)
    - Playwright-based with JavaScript rendering
    - Batch processing with retry logic
    - Rate limiting: 2-4 second delays between requests
    - Output: CSV files in outputs/ directory
    """
    def __init__(self, batch_number, min_delay=2, max_delay=4):
        self.batch_number = batch_number
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.max_retries = 3

    def scrape_batch(self, start_record, end_record):
        """
        Scrape a batch of DI codes from ETS website

        Features:
        - Automated browser control via Playwright
        - JavaScript-rendered content handling
        - Multiple search strategies (full name, short name, DI code)
        - Retry logic for failed lookups
        - Comprehensive logging
        - CSV output with validation status
        """
        # Implementation details in stagehand-workflow/ets_scraper.py
        pass

# Automated scraping infrastructure (ALL 4 TESTS COMPLETED ✅)
class DataCollector:
    def __init__(self):
        self.scrapers = {
            'toefl': TOEFLScraper(),        # ✅ COMPLETED - 14,749 records
            'ielts': IELTSScraper(),        # ✅ COMPLETED - 12,608 records
            'duolingo': DuolingoScraper(),  # ✅ COMPLETED - 4,018 records
            'pte': PTEScraper(),            # ✅ COMPLETED - 3,894 records
        }
        # Total: 35,269 raw records across 4 test providers

    def collect_all(self):
        """Daily automated collection"""
        for scraper in self.scrapers.values():
            data = scraper.collect()
            self.validate(data)
            self.store(data)

    def merge_batch_results(self):
        """
        Merge individual batch files and split by success/failure
        Implementation: stagehand-workflow/merge_batches.py
        """
        pass
```

**Data Collection Infrastructure** (ALL COMPLETED ✅):

1. **TOEFL Scraper (stagehand-workflow/ets_scraper.py)** ✅
   - **Status**: Production-ready, completed October 2025
   - **Records**: 15,147 total, 14,749 successful (97.4%)
   - **Technology**: Playwright + Python async
   - **Features**:
     - Batch processing (1,000 records per batch)
     - Parallel execution (6 batches simultaneously)
     - Intelligent retry logic (3 attempts per record)
     - Rate limiting to avoid blocking
     - Comprehensive logging to outputs/logs/
   - **Output Format**: CSV with DI Code, Org Name, Type, Country, Official ETS Name
   - **Execution Time**: ~40 hours for complete dataset

2. **Duolingo Scraper (scripts/duolingo_scrape_accepting_institutions.py)** ✅
   - **Status**: Production-ready, completed October 2025
   - **Records**: 4,018 unique institutions
   - **Technology**: Playwright + pagination handling
   - **Features**:
     - Pagination-based scraping (403 pages)
     - Obfuscated CSS class handling
     - Manual selector override capability
     - Deduplication by (name, location) tuple
     - JSONL and CSV output formats
     - Pilot mode for testing
   - **Output Files**:
     - `outputs/duolingo_orgs_canonical.csv` (4,018 deduplicated records)
     - `outputs/mappings/duolingo_orgs_raw.jsonl` (raw scrape data)
     - `outputs/mappings/duolingo_orgs_raw.csv` (raw scrape data)
   - **Execution Time**: 44.8 minutes for full scrape (all 403 pages)

3. **IELTS Scraper (scripts/ielts_scrape_who_accepts.py)** ✅
   - **Status**: Production-ready, completed October 2025
   - **Records**: 12,608 unique organizations
   - **Technology**: Playwright + pagination handling
   - **Features**:
     - Pagination-based scraping (1,577 pages, 8 cards per page)
     - Organization type classification (Education, Employer, Government)
     - Comprehensive location parsing (city, state, country)
     - Retry logic (3 attempts per page)
     - Rate limiting (2-4 second delays)
     - JSONL and CSV output formats
   - **Output Files**:
     - `outputs/ielts_orgs_canonical.csv` (12,608 deduplicated records)
     - `outputs/mappings/ielts_orgs_raw.jsonl` (raw scrape data)
     - `outputs/mappings/ielts_orgs_raw.csv` (raw scrape data)
   - **CSS Selectors**: `.organisation-card`, `.organisation-card__title`, `.organisation-card__address-wrapper-*`

4. **PTE Scraper** ✅
   - **Status**: Completed October 2025
   - **Records**: 3,894 organizations
   - **Output Files**:
     - `outputs/pte_organizations.csv` (3,894 records)
   - **Coverage**: Global institutions (AUS, GBR, USA, CAN, FIN, NZL, etc.)

5. **Batch Merger (stagehand-workflow/merge_batches.py)** ✅
   - Combines 16 individual batch files (TOEFL)
   - Splits into successful/failed records
   - Generates data quality reports
   - Logs: Timestamp, record counts, success rates

6. **Progress Monitor (stagehand-workflow/check_progress.sh)** ✅
   - Real-time batch progress tracking
   - ETA calculations based on current pace
   - Success rate monitoring
   - Batch-specific regex patterns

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

### Week 1: Infrastructure & Database
- Day 1-2: AWS account setup, VPC configuration
- Day 3: EC2, RDS, ElastiCache provisioning
- Day 4: Database schema creation and initial data
- Day 5: Basic API endpoints and testing

### Week 2: Quiz Engine & Lead Capture
- Day 1-2: Quiz flow implementation
- Day 3: Lead capture wall with validation
- Day 4: Recommendation algorithm
- Day 5: Session management with Redis

### Week 3: Partner Integration & WordPress
- Day 1-2: Partner course database and matching
- Day 3: Click tracking and attribution
- Day 4: WordPress plugin development
- Day 5: Frontend integration testing

### Week 4: Polish & Launch
- Day 1: WhatsApp/SMS integration
- Day 2: Performance optimization
- Day 3: Security audit and testing
- Day 4: Monitoring setup
- Day 5: Production deployment

## Conclusion

This technical implementation provides a robust, scalable foundation for TestSelector.com that prioritizes lead generation and partner monetization while maintaining excellent user experience. The architecture is designed to handle significant traffic growth while keeping infrastructure costs minimal, and can be successfully deployed within the 4-week timeline using the team's existing WordPress and Python expertise.

Key success factors:
- Mandatory lead capture maximizes conversion rates
- Partner integration in results drives immediate revenue
- Budget-conscious AWS architecture scales efficiently
- WhatsApp/SMS enables multi-channel engagement
- Comprehensive monitoring ensures optimal performance