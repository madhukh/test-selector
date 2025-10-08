# TestSelector.com Technical Implementation Document

## Table of Contents

1. [Executive Summary](#executive-summary)

2. [System Architecture Overview](#1-system-architecture-overview)
   - High-Level Architecture (AJAX-based)
   - Component Responsibilities
   - Critical User Flow
   - WordPress Implementation Details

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

7. [WordPress Integration](#6-wordpress-integration-simplified---no-plugin)
   - Direct Script Inclusion
   - Static Assets Structure
   - JavaScript Implementation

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
    - Test Format Change Management

11. [Deployment Process](#10-deployment-process)
    - EC2 Instance Setup
    - Database Setup
    - GitHub Actions CI/CD

12. [Monitoring & Analytics](#10-monitoring--analytics)
    - Key Metrics Dashboard
    - Conversion Funnel Tracking
    - CloudWatch Alarms

13. [Security & Compliance](#11-security--compliance)
    - Data Protection
    - API Security

14. [Implementation Timeline](#implementation-timeline)
    - Version-Based Implementation Plan

15. [Data Collection Strategy](#10-data-collection-strategy)
    - Test Data Requirements
    - Data Storage Schema

16. [Conclusion](#conclusion)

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
```

### Indexing Strategy

```sql
-- Performance-critical indexes
CREATE INDEX idx_leads_email ON leads(email);
CREATE INDEX idx_leads_created ON leads(created_at DESC);
CREATE INDEX idx_quiz_sessions_completed ON quiz_sessions(completed_at);
CREATE INDEX idx_partner_clicks_lead ON partner_clicks(lead_id);
CREATE INDEX idx_recommendations_lead ON recommendations(lead_id);
```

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

## 6. WordPress Integration (Simplified - NO Plugin)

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