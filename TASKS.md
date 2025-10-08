# Tasks Checklist - TestSelector.com
# Living Document - Last Updated: 2025-10-08

## 🎯 VERSION STRATEGY

### v0.5 - Current Prototype (✅ COMPLETE - ARCHITECTURE CHANGED)
- ✅ Basic quiz flow working
- ✅ EC2 deployment running (18.136.193.4)
- ~~WordPress plugin created~~ **DEPRECATED: Switching to script tag approach**
- ~~iframe embedding~~ **DEPRECATED: Using inline AJAX instead**
- ✅ Mock recommendations displaying
- ✅ Bitbucket repository setup

### v1.0 - Production MVP (🚧 IN PROGRESS - ARCHITECTURE REFACTOR)
**Goal**: Real leads with real data for 3 use cases
**Timeline**: 2-3 weeks (1 week added for architecture refactor)
**Status**: ~20% complete (reset due to architecture change)
**NEW APPROACH**: WordPress + JavaScript/AJAX (NO iframe, NO plugin)

### v1.5 - Lead Quality Enhancement (📋 PLANNED)
**Goal**: Zoho CRM integration, lead scoring, email sequences
**Timeline**: Week 3

### v2.0 - Partner Integration (📋 FUTURE)
**Goal**: Dynamic Galvanize API, commission tracking, WhatsApp campaigns
**Timeline**: Month 2

### v3.0 - Scale & Optimize (📋 FUTURE)
**Goal**: ML recommendations, multi-language, advanced SEO
**Timeline**: Month 3+

---

## v1.0 PRODUCTION MVP - PRIORITY TASKS

### 🔴 CRITICAL: WordPress Content & Pages (✅ COMPLETE)
**Goal**: Live site with meaningful content while backend is refactored
- [x] Create homepage with hero section and quiz CTA button
- [x] Add TOEFL/IELTS/PTE comparison cards to homepage
- [x] ~~Create About page~~ - REMOVED (keeping site minimal)
- [x] Create Privacy Policy page (comprehensive legal content)
- [x] Create Terms of Service page (with proper disclaimers)
- [x] ~~Create Contact page~~ - REMOVED (keeping site minimal)
- [x] Configure homepage CTA to open quiz.testselector.com in new tab
- [x] Create custom blank WordPress template to remove theme elements
- [x] Implement nuclear CSS overrides for clean rendering
- [x] Use Gutenberg HTML blocks to prevent wpautop corruption

### 🔴 CRITICAL: Frontend Architecture Change
**NEW APPROACH: JavaScript/AJAX instead of iframe**
- [ ] Build standalone JavaScript quiz component (quiz-app.js)
- [ ] Create Tailwind CSS styling (quiz.css)
- [ ] Set up CloudFlare CDN for static assets
- [ ] Test script tag inclusion on WordPress page
- [ ] Remove old WordPress plugin code (iframe approach)
- [ ] Implement AJAX calls to FastAPI backend

### 🔴 CRITICAL: Backend API Refactor
**FastAPI must return JSON only (NO HTML)**
- [ ] Refactor /api/v1/quiz/start endpoint (return JSON)
- [ ] Refactor /api/v1/quiz/question endpoint (return JSON with question data)
- [ ] Refactor /api/v1/quiz/capture-lead endpoint (validate and store)
- [ ] Refactor /api/v1/quiz/results endpoint (return JSON with recommendations)
- [ ] Remove all HTML template rendering from FastAPI
- [ ] Add CORS configuration for WordPress domain

### 🔴 CRITICAL: Lead Capture Implementation
- [ ] Build lead capture modal in JavaScript
- [ ] Add email validation (real-time verification)
- [ ] Add mobile number formatting with country codes
- [ ] Implement mandatory capture (block results without submission)
- [ ] Test lead capture flow (must achieve 95% capture rate)
- [ ] Add "One step away from your results!" compelling copy

### Infrastructure & Database
- [ ] Install PostgreSQL on existing EC2 instance (18.136.193.4)
- [ ] Migrate from SQLite to PostgreSQL
- [ ] Install/configure Redis on EC2 for sessions
- [ ] Set up automated database backup script
- [ ] Configure proper environment variables (.env file)
- [ ] Configure PostgreSQL connection pooling
- [ ] Update FastAPI deployment on EC2 with new endpoints
- [ ] Configure CloudFlare CDN for quiz-app.js and quiz.css
- [ ] Point api.testselector.com to EC2 (18.136.193.4)
- [ ] Point cdn.testselector.com to CloudFlare

### Real Data Collection
- [ ] Collect TOEFL requirements for top 50 universities
- [ ] Collect IELTS requirements for top 50 universities
- [ ] Add immigration requirements for USA, UK, Canada, Australia
- [ ] Add professional certification requirements (healthcare, engineering)
- [ ] Create data update scripts (weekly refresh)
- [ ] Store TOEFL January 2026 format changes

### Three Use Case Implementation

#### 1. Study Abroad Flow
- [ ] Create university selection step
- [ ] Add country selection (15 countries)
- [ ] Add program level (undergrad/grad/PhD)
- [ ] Implement score requirement matching
- [ ] Add timeline consideration logic
- [ ] Display university-specific recommendations

#### 2. Immigration Flow  
- [ ] Add visa type selection (PR, work, family)
- [ ] Implement point calculation for Express Entry
- [ ] Add UK point-based system logic
- [ ] Show immigration score requirements
- [ ] Add pathway-specific recommendations
- [ ] Include processing time estimates

#### 3. Professional Certification Flow
- [ ] Add profession selection (healthcare, engineering, teaching)
- [ ] Implement OET vs IELTS logic for healthcare
- [ ] Add licensing body requirements
- [ ] Show profession-specific test options
- [ ] Include validity period information
- [ ] Add regional variations (state/province)

### Basic Galvanize Integration
- [ ] Create hardcoded Galvanize course data
- [ ] Display Galvanize courses in results (prominent placement)
- [ ] Add "Sister Company" or "Recommended" badges
- [ ] Include course pricing and features
- [ ] Add tracking URLs for click analytics
- [ ] Test course display on all device types

### WordPress & Deployment (Simplified - No Plugin)
- [ ] Add script tag to WordPress page: `<div id="testselector-quiz-container"></div>`
- [ ] Include CDN scripts: quiz-app.js and quiz.css
- [ ] Test inline quiz rendering on Hostinger site
- [ ] Configure API endpoint URL in JavaScript
- [ ] Test quiz flow end-to-end (no iframe)
- [ ] Set up domain when purchased (testselector.com)
- [ ] Configure proper SSL certificate with domain
- [ ] Point api.testselector.com to FastAPI backend
- [ ] Point cdn.testselector.com to CloudFlare

---

## v1.5 LEAD QUALITY ENHANCEMENT

### Zoho CRM Integration
- [ ] Set up Zoho CRM account and API access
- [ ] Create lead scoring algorithm (0-100 based on responses)
- [ ] Implement lead segmentation (hot/warm/cold)
- [ ] Set up lead assignment rules for Galvanize team
- [ ] Create automated lead nurturing workflows
- [ ] Build lead quality dashboard

### Email Marketing Setup
- [ ] Configure Zoho Campaigns or SendGrid
- [ ] Create welcome email template
- [ ] Design 3-email follow-up sequence
- [ ] Build test preparation tips email series
- [ ] Set up triggered emails based on quiz responses
- [ ] Implement email performance tracking

### WhatsApp/SMS Foundation
- [ ] Set up Zoho Campaigns for WhatsApp
- [ ] Create WhatsApp Business account
- [ ] Design message templates (results ready, tips, offers)
- [ ] Implement opt-in collection in quiz
- [ ] Test WhatsApp message delivery
- [ ] Set up SMS fallback via Twilio

### A/B Testing Framework
- [ ] Implement A/B testing for quiz questions
- [ ] Test different lead capture copy
- [ ] Experiment with result page layouts
- [ ] Test partner course placements
- [ ] Measure conversion improvements
- [ ] Document winning variations

---

## v2.0 FULL PARTNER INTEGRATION

### Dynamic Galvanize Integration
- [ ] Build Galvanize course API endpoint
- [ ] Implement real-time course availability
- [ ] Add dynamic pricing based on promotions
- [ ] Create course recommendation algorithm
- [ ] Build enrollment tracking system
- [ ] Implement commission calculation

### Partner Management System
- [ ] Create partner onboarding portal
- [ ] Build partner dashboard for analytics
- [ ] Implement commission tracking
- [ ] Add conversion attribution system
- [ ] Create partner API documentation
- [ ] Set up automated reporting

### WhatsApp/SMS Campaigns
- [ ] Launch automated WhatsApp campaigns
- [ ] Implement drip campaigns based on user journey
- [ ] Create re-engagement campaigns
- [ ] Build abandoned quiz recovery flow
- [ ] Add promotional message system
- [ ] Track message engagement metrics

### Advanced Analytics
- [ ] Implement conversion funnel tracking
- [ ] Build cohort analysis system
- [ ] Create LTV prediction model
- [ ] Add revenue attribution tracking
- [ ] Build real-time analytics dashboard
- [ ] Implement custom event tracking

---

## COMPLETED WORK (v0.5 Prototype)

### AWS Infrastructure ✅
- ✅ Launch EC2 t3a.nano instance (18.136.193.4)
- ✅ Configure VPC and security groups
- ✅ Install Python 3.12, PostgreSQL client, Redis client
- ✅ Deploy FastAPI application
- ✅ Configure Nginx reverse proxy
- ✅ Set up self-signed SSL certificate
- ✅ Configure Supervisor for process management
- ✅ CORS enabled for cross-origin requests

### WordPress Setup ✅
- ✅ Install WordPress on Hostinger
- ✅ Configure custom domain testselector.com
- ✅ Configure basic WordPress settings
- ✅ Install Elementor page builder
- ✅ Install security plugins (Wordfence)
- ✅ Install backup solution (UpdraftPlus)
- ✅ Install caching (LiteSpeed Cache)
- ✅ Install WP Mail SMTP and Redirection plugins

### WordPress Plugin Development ✅ (DEPRECATED - Will be replaced)
- ✅ Create testselector-quiz plugin structure
- ✅ Implement jQuery-based quiz.js with iframe
- ✅ Create quiz.css styling
- ✅ Configure HTTPS API endpoint
- ✅ Create admin settings page
- ✅ Add shortcode support [testselector_quiz]
- ⚠️ **DEPRECATED**: iframe approach replaced with script tag inclusion

### Version Control ✅
- ✅ Create Bitbucket repository (bitbucket.org:entrayn/test-selector)
- ✅ Initialize git and commit code
- ✅ Create deployment scripts
- ✅ Set up .gitignore
- ✅ Create feature/three-path-quiz-flow branch

### FastAPI Backend (v0.5) ✅
- ✅ FastAPI application structure with main.py
- ✅ Database integration with SQLite
- ✅ Recommendation engine (recommendation_engine.py)
- ✅ `/api/submit-quiz` endpoint
- ✅ `/api/leads` endpoint
- ✅ `/api/health` endpoint
- ✅ Basic quiz flow working
- ⚠️ **NEEDS REFACTOR**: Must change to new JSON-only API structure

---

## PENDING ITEMS (Not Version-Specific)

### Domain & Accounts
- ✅ Purchase testselector.com domain (COMPLETE)
- ✅ Configure DNS: testselector.com → WordPress/Hostinger (COMPLETE)
- ✅ Configure subdomain: quiz.testselector.com → EC2 18.136.193.4 (COMPLETE)
- ⏳ Purchase testselector.io and testselector.net for brand protection
- ⏳ Set up CloudFlare account for CDN
- ⏳ Set up SendGrid/Mailgun for email services

### Documentation & Planning
- ⏳ Set up project management tool (Trello/Notion)
- ✅ Data collection strategy integrated into Technical Implementation
- ✅ Version-based roadmap created (v0.5 → v1.0 → v1.5 → v2.0)

---

## Notes

- **Current Focus**: v1.0 Production MVP - Architecture Refactor
- **ARCHITECTURE CHANGE**: Switched from iframe to AJAX-based integration
  - Frontend: Standalone JavaScript component (no WordPress plugin)
  - Backend: FastAPI JSON API only (no HTML rendering)
  - Integration: Simple script tag inclusion on WordPress pages
- **Priority**:
  1. Build quiz-app.js JavaScript component
  2. Refactor FastAPI to JSON-only endpoints
  3. Lead capture wall + real data + 3 use cases
- **Timeline**: 2-3 weeks for v1.0 (1 week added for refactor)
- **Next Steps**:
  1. Build standalone JavaScript quiz component
  2. Refactor FastAPI endpoints to return JSON only
  3. Set up CloudFlare CDN for static assets
  4. Implement mandatory lead capture in JavaScript
  5. Set up PostgreSQL database
  6. Collect real test requirements data

*Owner: Development Team*
*Last Review: 2025-10-07*
*Next Review: Daily during v1.0 development*
