# TestSelector.com Product Requirements Document

## Table of Contents

1. [Executive Summary](#executive-summary)
   - Product Vision
   - Value Proposition
   - Target Market
   - Success Metrics & KPIs
   - Implementation Strategy

2. [User Personas](#user-personas)
   - Graduate School Applicant
   - Undergraduate International Student
   - Skilled Immigration Applicant
   - Healthcare Professional
   - Family Immigration Applicant
   - Working Professional

3. [User Stories & Epics](#user-stories--epics)
   - Quiz Experience
   - Test Recommendation Engine
   - Lead Capture & Conversion
   - Content & SEO
   - Partner Integration
   - Data Management

4. [Feature Requirements](#feature-requirements)
   - Core Quiz Engine
   - Recommendation Algorithm
   - Test Version Management
   - Lead Capture & CRM Integration
   - Partner Integration Platform
   - SEO Content Management

5. [Non-Functional Requirements](#non-functional-requirements)
   - Performance Requirements
   - SEO Requirements
   - Conversion Optimization
   - Security & Compliance

6. [Data Requirements](#data-requirements)
   - Test Information Database
   - University Requirements Database
   - Immigration Requirements Database
   - Professional Requirements Database

7. [Success Metrics](#success-metrics)
   - Traffic Metrics
   - Conversion Metrics
   - Revenue Metrics

8. [Technical Integration Approach](#technical-integration-approach)
   - WordPress + FastAPI Architecture

9. [MVP Scope (4 Weeks)](#mvp-scope-4-weeks)
   - Week-by-week breakdown

10. [Risks & Assumptions](#risks--assumptions)
    - Technical Risks
    - Business Risks
    - Key Assumptions
    - Data Collection Challenges

11. [Marketing Strategy & Implementation](#marketing-strategy--implementation)
    - Strategic Positioning
    - SEO & Keyword Strategy
    - Homepage Design Specification
    - Complete Site Architecture
    - Brand Identity Specifications
    - Technical SEO Requirements
    - Internal Linking Strategy
    - Content Calendar
    - Implementation Roadmap
    - Success Metrics
    - Resources Required
    - Maintenance Plan
    - Key Differentiators

12. [Next Steps: Execute Week 1](#next-steps-execute-week-1)

---

## Executive Summary

### Product Vision
TestSelector.com is the definitive English proficiency test recommendation platform that simplifies the complex landscape of English language testing for students, immigrants, and professionals worldwide. By providing personalized test recommendations through an intelligent quiz system, we bridge the gap between test-taker confusion and informed decision-making while generating high-quality leads for our test preparation partners.

### Value Proposition
**For Users**: Eliminates confusion in English test selection by providing personalized recommendations based on specific goals, timeline, location, and requirements through an engaging, mobile-optimized quiz experience.

**For Business**: Generates high-quality, intent-driven leads while capturing massive organic traffic through comprehensive SEO content covering all English testing scenarios across 15 key markets.

### Target Market
- **Primary**: International students applying to universities (60% of traffic)
- **Secondary**: Immigration applicants seeking PR/citizenship (25% of traffic)  
- **Tertiary**: Working professionals requiring English certification (15% of traffic)

### Success Metrics & KPIs
**Traffic Objectives**:
- 500,000+ monthly organic visitors within 6 months
- 10,000+ quiz completions per month
- 15+ countries generating significant traffic

**Conversion Objectives**:
- 60% quiz completion rate
- 5% partner course click-through rate from recommendations
- 2% lead-to-sale conversion rate for high-intent segments

**Revenue Model**:
- **Primary**: Lead generation sales to test prep companies ($10-50 per qualified lead)
- **Secondary**: Affiliate commissions from partner course sales (20-30% commission from Galvanize - sister company)
- **Projected**: $10K+ monthly revenue by month 6

### Implementation Strategy (Version-Based)
**v0.5 Prototype** (✅ Complete): Basic quiz flow, mock data, infrastructure setup
**v1.0 Production MVP** (Current): Mandatory lead capture, real test data, 3 use cases
**v1.5 Lead Quality**: Zoho CRM integration, lead scoring, email automation
**v2.0 Partner Integration**: Dynamic Galvanize API, commission tracking, WhatsApp campaigns
**v3.0 Scale & Optimize**: ML recommendations, multi-language, advanced SEO

## User Personas

### Persona 1: Graduate School Applicant - "Academic Anna"
**Demographics**: 22-26 years old, international student, bachelor's degree holder
**Location**: India, China, South Korea, Brazil
**Goals**: Gain admission to top-tier US/UK graduate programs (MBA, MS Engineering, etc.)
**Pain Points**: 
- Confused between TOEFL, IELTS, and newer options like Duolingo
- Tight application deadlines with limited test slots
- Need to understand score requirements for target universities
**Behavior**: Research-intensive, reads multiple sources, seeks peer opinions on forums
**Decision Factors**: University acceptance rates, test difficulty, score validity period
**Quote**: "I need to know which test gives me the best chance at getting into Stanford's MBA program"

### Persona 2: Undergraduate International Student - "Freshman Felix"  
**Demographics**: 17-19 years old, high school graduate, first-time test taker
**Location**: Vietnam, Thailand, Mexico, Turkey
**Goals**: Meet English requirements for undergraduate admission to English-speaking countries
**Pain Points**:
- No prior experience with standardized English tests
- Family pressure to choose the "best" test
- Budget constraints for test fees and preparation
**Behavior**: Mobile-first, relies on social media and YouTube for research
**Decision Factors**: Test cost, preparation time required, acceptance by target schools
**Quote**: "My parents want me to study in Canada, but I don't know if I should take IELTS or TOEFL"

### Persona 3: Skilled Immigration Applicant - "Career Clara"
**Demographics**: 28-35 years old, working professional, technical background
**Location**: India, Philippines, Nigeria, Pakistan
**Goals**: Obtain permanent residency or work visa for better career opportunities
**Pain Points**:
- Immigration point systems require specific test scores
- Balancing test preparation with full-time work
- Different countries accept different tests
**Behavior**: Focused on efficiency, prefers official sources, time-constrained research
**Decision Factors**: Immigration point optimization, test validity for PR applications
**Quote**: "I need the highest possible score for Canada's Express Entry system - which test should I prioritize?"

### Persona 4: Healthcare Professional - "Doctor David"
**Demographics**: 30-40 years old, medical/nursing professional, seeking international practice
**Location**: India, Philippines, Egypt, Kenya
**Goals**: Meet English proficiency requirements for medical licensing abroad
**Pain Points**:
- Professional bodies require specific tests (OET vs IELTS)
- High stakes - career depends on meeting exact score requirements
- Limited test preparation time due to work commitments
**Behavior**: Seeks authoritative sources, consults professional networks
**Decision Factors**: Professional body acceptance, test relevance to medical context
**Quote**: "I'm a registered nurse wanting to work in Australia - do I need OET or will IELTS Academic work?"

### Persona 5: Family Immigration Applicant - "Parent Patricia"
**Demographics**: 35-45 years old, accompanying spouse/parent, variable English proficiency
**Location**: China, Middle East, Eastern Europe
**Goals**: Meet minimum English requirements for family immigration
**Pain Points**:
- Lower English proficiency creates test anxiety
- Needs easiest possible pathway to meet requirements
- Limited familiarity with Western testing systems
**Behavior**: Cautious decision-maker, seeks reassurance and support
**Decision Factors**: Test difficulty, availability of preparation resources in native language
**Quote**: "I just need to pass the English requirement to join my husband in New Zealand - what's the easiest option?"

### Persona 6: Working Professional - "Engineer Emma"
**Demographics**: 25-32 years old, engineering/IT professional, seeking career advancement
**Location**: Germany, UAE, Singapore, Japan
**Goals**: Meet English requirements for professional certification or job opportunities
**Pain Points**:
- Employer or certification body requires specific English proficiency
- Balancing test preparation with career responsibilities
- Uncertainty about required proficiency level
**Behavior**: Systematic approach, compares options methodically
**Decision Factors**: Employer acceptance, test scheduling flexibility, score validity period
**Quote**: "My company in Germany requires English certification for promotion - which test is most widely accepted?"

## User Stories & Epics

### Epic 1: Quiz Experience
**Goal**: Provide an engaging, mobile-optimized quiz that captures user intent and delivers personalized recommendations

**US-1.1**: As a Graduate School Applicant, I want to start a quick quiz about my study goals so that I can get personalized test recommendations without reading lengthy articles.
- **Acceptance Criteria**:
  - Quiz loads in <2 seconds on mobile devices
  - First question appears immediately without registration
  - Progress indicator shows completion percentage
  - Questions are contextual and relevant to study abroad goals

**US-1.2**: As an Immigration Applicant, I want the quiz to understand my target country and visa type so that recommendations consider immigration-specific requirements.
- **Acceptance Criteria**:
  - Country selection includes all 15 target markets
  - Visa type options cover skilled migration, family, student pathways
  - Quiz logic branches based on immigration vs academic goals
  - Immigration point systems are considered in recommendations

**US-1.3**: As a Healthcare Professional, I want the quiz to recognize my profession so that I receive recommendations including specialized tests like OET.
- **Acceptance Criteria**:
  - Professional categories include healthcare, engineering, teaching, finance
  - OET appears as option only for relevant professions
  - Test recommendations explain professional body acceptance
  - Links provided to professional registration requirements

**US-1.4**: As a time-constrained user, I want to complete the quiz in under 3 minutes so that I can get recommendations without significant time investment.
- **Acceptance Criteria**:
  - Quiz contains 7-10 questions maximum
  - Average completion time under 3 minutes
  - Skip options available for non-essential questions
  - Progress saved if user needs to pause

### Epic 2: Test Recommendation Engine
**Goal**: Deliver accurate, personalized test recommendations based on quiz responses and current requirements

**US-2.1**: As a user completing the quiz, I want to receive 2-3 specific test recommendations with clear explanations so that I understand why each test suits my situation.
- **Acceptance Criteria**:
  - Maximum 3 tests recommended per user
  - Each recommendation includes clear reasoning
  - Pros/cons listed for each recommended test
  - Alternative options mentioned with brief explanations

**US-2.2**: As a Graduate School Applicant, I want recommendations to consider the new TOEFL format (January 2026) so that I receive current and accurate advice.
- **Acceptance Criteria**:
  - TOEFL recommendations reference 2026 format changes
  - Score conversion between old/new formats explained
  - University acceptance of new format confirmed [TO BE RESEARCHED]
  - Timeline considerations for format transition included

**US-2.3**: As an Immigration Applicant, I want recommendations to show how test scores impact my immigration points so that I can optimize my application strategy.
- **Acceptance Criteria**:
  - Immigration point calculations displayed for relevant countries
  - Score requirements clearly stated for each pathway
  - Point optimization strategies provided
  - Links to official immigration websites included

### Epic 3: Lead Capture & Conversion
**Goal**: Convert quiz users into qualified leads for test preparation partners while providing value

**US-3.1**: As a user completing the quiz, I must provide my contact information to view my personalized recommendations so that I can receive my results and follow-up resources.
- **Acceptance Criteria**:
  - Email and mobile number capture required BEFORE showing results
  - Form appears after final quiz question
  - Clear value proposition: "Get your personalized recommendations"
  - Email validation and mobile number formatting
  - Option to receive WhatsApp/SMS updates

**US-3.2**: As a user viewing my recommendations, I want to see relevant partner courses and services integrated into my results so that I can immediately explore preparation options.
- **Acceptance Criteria**:
  - Partner links prominently displayed in results
  - "Recommended by TestSelector" badges on partner courses
  - Special offers/discounts highlighted
  - Multiple partner options per test type
  - Clear CTAs: "Start Preparing Now", "Get 20% Off", etc.

**US-3.3**: As a user interested in test preparation, I want to see course options that match my budget and timeline so that I can find suitable preparation programs.
- **Acceptance Criteria**:
  - Partner courses filtered by user's budget responses
  - Timeline-appropriate courses prioritized
  - Free trial options highlighted
  - Direct enrollment links with tracking

### Epic 4: Content & SEO
**Goal**: Attract 500,000+ monthly organic visitors through comprehensive, search-optimized content

**US-4.1**: As a user searching for test information, I want to find comprehensive comparison articles so that I can understand differences between tests.
- **Acceptance Criteria**:
  - Complete test comparison pages for all major combinations
  - SEO-optimized for high-volume comparison keywords
  - Regular updates for test format changes
  - User-generated content integration (comments, reviews)

**US-4.2**: As a user in a specific country, I want to find content relevant to my location so that I understand local test requirements and availability.
- **Acceptance Criteria**:
  - Country-specific landing pages for all 15 target markets
  - Local test center information included
  - Country-specific university/immigration requirements
  - Local language support where feasible [TO BE RESEARCHED]

### Epic 5: Partner Integration
**Goal**: Seamlessly integrate test preparation partners to monetize traffic while maintaining user trust

**US-5.1**: As a test preparation company, I want to receive qualified leads that match my target criteria so that I can achieve good conversion rates.
- **Acceptance Criteria**:
  - Lead qualification criteria customizable per partner
  - Lead scoring based on quiz responses and behavior
  - Real-time lead delivery via API or dashboard
  - Lead quality feedback mechanism for optimization

**US-5.2**: As a partner, I want my courses to be recommended to relevant users so that I receive high-intent traffic.
- **Acceptance Criteria**:
  - Course recommendations based on user preferences
  - A/B testing capability for partner recommendations
  - Performance tracking for partner placements
  - Revenue sharing reporting and analytics

### Epic 6: Data Management
**Goal**: Maintain accurate, current test and requirement data while generating actionable business insights

**US-6.1**: As the business, I want to track user behavior through the quiz funnel so that I can optimize conversion rates.
- **Acceptance Criteria**:
  - Complete funnel analytics from landing to conversion
  - A/B testing framework for quiz optimization
  - User behavior heat mapping and session recording
  - Conversion attribution to traffic sources

**US-6.2**: As a content manager, I want to maintain current test information so that recommendations remain accurate.
- **Acceptance Criteria**:
  - CMS for test information and requirements
  - Change tracking and approval workflows
  - Automated alerts for test format changes
  - Data validation and quality checks

## Feature Requirements

### Core Quiz Engine
**Adaptive Questioning System**:
- Dynamic question flow based on previous responses
- 7-10 questions maximum for optimal completion rates
- Question types: Multiple choice, dropdown, slider scales
- Conditional logic for profession-specific questions
- Progress saving for partial completions

**Question Flow**:
1. **Primary Goal** (Study abroad, Immigration, Professional certification)
2. **Target Location** (15 countries with tier-based prioritization)
3. **Timeline** (Immediate, 1-3 months, 3-6 months, 6+ months)
4. **Degree Level/Visa Type/Profession** (conditional based on goal)
5. **Specific Institution/Program** (optional)
6. **Budget Considerations** (optional)
7. **Test Format Preference** (computer vs paper)
8. **Previous Test Experience** (optional)
9. **LEAD CAPTURE WALL** (Email + Mobile required)
10. **RESULTS PAGE** (Recommendations + Partner Links)

### Recommendation Algorithm
**Core Logic Engine**:
- Multi-factor scoring system weighing user responses
- Test availability and scheduling considerations
- Current test format compatibility (TOEFL 2025 changes)
- Immigration point optimization for relevant users
- Professional body requirements integration

**Scoring Weights** [INITIAL ESTIMATES - needs A/B testing]:
- Test acceptance (40% weight)
- Timeline feasibility (30% weight)
- Cost optimization (20% weight)
- Format preference (10% weight)

**Recommendation Output**:
- Primary recommendation with confidence score
- Alternative option with comparison rationale
- **Integrated partner links and courses**:
  - "Top Recommended Courses" section
  - Partner course cards with pricing and features
  - "Exclusive Offer" badges for special discounts
  - Direct enrollment CTAs ("Start Free Trial", "Get 20% Off")
- Clear next steps with partner solutions
- Timeline recommendations for test taking

### Test Version Management System
**TOEFL 2025 Format Tracking**:
- Old vs new format comparison tables
- Score conversion algorithms [TO BE RESEARCHED]
- University acceptance policies for new format [TO BE RESEARCHED]
- Registration deadline tracking for format transition

**Multi-Test Database**:
- Test specifications: duration, sections, scoring, cost
- Regular updates for format changes and policy updates
- Version control for historical comparisons
- Test center availability data [TO BE RESEARCHED]

### Lead Capture & CRM Integration
**Lead Capture Wall**:
- **Mandatory capture BEFORE results**: Email + mobile number required
- **Placement**: After final quiz question, before recommendations
- **Messaging**: "Get Your Personalized Test Recommendations"
- **Fields**: 
  - Email (required, validated)
  - Mobile number with country code (required)
  - WhatsApp opt-in checkbox (optional)
  - Marketing consent checkbox (pre-checked)
- **No results shown without contact info** - maximizes capture rate

**CRM Data Flow**:
- Lead scoring based on quiz responses and behavior
- Automated tagging by goal type, location, timeline
- Integration with email marketing platform
- Partner lead distribution system
- SMS/WhatsApp integration for follow-up

### Partner Integration Platform
**Course Recommendation Engine**:
- Partner course database with filtering capabilities
- Dynamic recommendations based on user profile
- A/B testing framework for partner placements
- Revenue optimization through recommendation rotation

**Confirmed Partners**:
- Galvanize Test Prep (20-30% commission on TOEFL/IELTS courses)
- ETS (Flat fee per TOEFL registration with discount code)

**Target Partners** [TO BE PURSUED]:
- PTE preparation providers
- Duolingo English Test prep
- OET healthcare preparation
- Immigration consultants
- University application services

### SEO Content Management
**Programmatic Content Generation**:
- Template-based pages for test comparisons
- Country-specific landing page generation
- Goal-based content variations
- Automated internal linking optimization

**Content Categories Required**:
1. **Test Guides** (5 comprehensive guides: TOEFL, IELTS, PTE, Duolingo, Cambridge)
2. **Test Comparisons** (10 comparison articles for major combinations)
3. **Country Guides** (15 country-specific landing pages)
4. **Goal-Based Guides** (Higher Education, Immigration, Professional)
5. **News & Updates** (Blog for format changes and policy updates)

## Non-Functional Requirements

### Performance Requirements
**Loading Speed**:
- Homepage load time: <3 seconds globally
- Quiz page load time: <2 seconds
- Recommendation results: <3 seconds generation time
- Mobile performance score: >90 on Google PageSpeed Insights

**Scalability Targets**:
- Support 10,000 concurrent quiz users
- Handle 1M+ quiz sessions/month
- Database query optimization for <200ms response time
- CDN implementation for global content delivery

### SEO Requirements
**Technical SEO**:
- Core Web Vitals compliance (LCP <2.5s, FID <100ms, CLS <0.1)
- Mobile-first indexing optimization
- Structured data implementation (Schema.org)
- XML sitemap generation

**Target Keywords**:
- "which english test should I take" (5,400/month)
- "TOEFL vs IELTS" (14,800/month)
- "english test for [country] visa" (8,000+/month)
- "english test for [country] immigration" (12,000+/month)
- Country and profession-specific long-tail keywords

### Conversion Optimization
**Quiz Completion Targets**:
- 60% completion rate from quiz start to finish
- **95% lead capture rate** (mandatory before results)
- **100% email + mobile capture** (required fields)
- 80% mobile completion rate
- Average time to complete: <3 minutes

**Lead Quality Metrics**:
- Email validation and verification
- Mobile number validation with country code
- Lead scoring accuracy
- Geographic targeting accuracy
- Intent classification accuracy
- WhatsApp opt-in rate: 40%+ target

### Security & Compliance
**Data Protection**:
- GDPR compliance for EU visitors
- CCPA compliance for California users
- Cookie consent management
- Data retention policies

**Technical Security**:
- SSL encryption for all pages
- Form validation and sanitization
- API rate limiting (100 requests/minute)
- Regular security audits

## Data Requirements

### Test Information Database
**Core Test Data**:
- TOEFL (including 2026 format changes) [PARTIAL DATA - needs updates]
- IELTS Academic & General Training
- PTE Academic
- Duolingo English Test
- Cambridge English (C1 Advanced, C2 Proficiency)
- OET (healthcare professionals)
- TOEIC (business English)
- CELPIP (Canada-specific)

**Data Points per Test**:
- Formats and versions available
- Pricing by country [TO BE RESEARCHED - 15 countries × 8 tests]
- Test center locations [TO BE RESEARCHED]
- Score validity periods
- Format change schedules [TO BE MONITORED]

### University Requirements Database
[TO BE RESEARCHED]
- Top 100 global universities minimum
- Test preferences and minimum scores
- Program-specific requirements
- Conditional admission policies

### Immigration Requirements Database
**15 Target Countries with Specific Requirements**:

**Tier 1 Markets**:
- **USA**: H-1B (no formal requirement), Green Card (varies), Student visa (TOEFL 80-100)
- **UK**: Skilled Worker (IELTS UKVI 4.0+), Student (6.0+), Family (A1-B1 levels)
- **Canada**: Express Entry (CLB 7-9/IELTS 6.0-7.0), Provincial Nominee (CLB 4-7)
- **Australia**: Skilled (IELTS 6.0+), Points system (7.0=10pts, 8.0=20pts)
- **New Zealand**: Skilled Migrant (IELTS 6.5), Essential Skills (varies)

**Tier 2 Growth Markets**:
- **Germany**: EU Blue Card (B1 German or English), Job Seeker visa (B2 expected)
- **Netherlands**: Highly Skilled Migrant (no formal requirement), EU Blue Card
- **Ireland**: Critical Skills (no requirement), General Employment Permit
- **France**: Talent Passport (French preferred), EU Blue Card
- **Switzerland**: Work permits (canton-specific, local language preferred)

**Tier 3 Emerging Markets**:
- **Singapore**: Employment Pass (practical English), Tech.Pass, PR applications
- **Japan**: Highly Skilled Professional (points for English), Engineer visa
- **South Korea**: Points system (English adds points), E-7 visa
- **Hong Kong**: [TO BE RESEARCHED] - Employment visa requirements
- **UAE**: Golden Visa (no requirement), Employment visa (employer-specific)

**Data Points Tracked**:
- Minimum test scores per visa category
- Point calculations for English proficiency
- Test validity periods (usually 2 years)
- Processing advantages for higher scores
- Alternative pathways and exemptions

### Professional Requirements Database
[TO BE RESEARCHED]
**Key Professions**:
- Healthcare (doctors, nurses, pharmacists)
- Engineering (various disciplines)
- Teaching
- Finance/Accounting
- Information Technology

### Data Quality Standards & Normalization

**Normalization Pipeline (Completed October 10, 2025)**:

TestSelector.com maintains high data quality standards through a robust normalization pipeline that prepares raw institutional data for fuzzy matching and database insertion. The normalization process preserves institutional identity while enabling effective deduplication.

**Normalization Rules Applied**:
1. **Case Normalization**: Convert all names to lowercase for consistent matching
2. **Location Extraction**: Extract city and country information when embedded in names
3. **Punctuation Removal**: Strip quotes, commas, periods, ampersands for clean text
4. **Whitespace Cleanup**: Replace hyphens/slashes with spaces, remove extra whitespace
5. **Pattern Protection**: Preserve "University of [City]" institutional names (critical bug fix)

**Critical Bug Fix (October 10, 2025)**:
- **Issue**: Location removal was over-stripping institutional names
- **Example**: "University of Toronto" → "university of" ❌
- **Impact**: 176 institutions incorrectly normalized across all datasets
- **Solution**: Pattern detection using regex `\b(university|college|institute|school|academy) of [city]`
- **Result**: All 176 records corrected, institutional identity preserved

**Normalized Dataset Statistics**:

| Dataset  | Total Records | Unique Normalized | Duplicates | Quality Score |
|----------|---------------|-------------------|------------|---------------|
| Duolingo | 4,018         | 4,012             | 16 (0.4%)  | 99.6%         |
| PTE      | 3,892         | 3,734             | 154 (4.0%) | 96.0%         |
| IELTS    | 12,608        | 11,192            | 1,413 (11.2%) | 88.8%      |
| **Total**| **20,518**    | **18,938**        | **1,583**  | **92.3%**     |

**Duplicate Analysis**:
- IELTS has highest duplicate count (1,413) due to multi-location organizations
- Examples: "University" (198 locations), "IDP Education" (100 offices), "British Embassy" (70 countries)
- These are **legitimate duplicates**, not data quality issues
- Multi-campus universities, government agencies, and education franchises operate globally

**Data Quality Validation**:
- ✅ Pattern protection prevents over-stripping of institutional names
- ✅ City/country extraction preserves complete location data
- ✅ Normalization reports document all transformations
- ✅ Original names preserved in JSONB fields for audit trail
- ✅ Ready for fuzzy matching using Levenshtein distance

**Output Files**:
- `outputs/cleaned_datasets/duolingo_institutions_normalized.csv`
- `outputs/cleaned_datasets/pte_institutions_normalized.csv`
- `outputs/cleaned_datasets/ielts_institutions_normalized.csv`
- `outputs/logs/` - Detailed normalization reports

### 🎯 Final ETL Output (October 31, 2025)

**Status**: ✅ **MERGE & DEDUPLICATION COMPLETE**

After normalization, all 4 datasets were merged, filtered for educational institutions only, and deduplicated to produce the final production-ready dataset.

**Final Dataset**: `unique_universities.csv`
- **Records**: 20,485 unique educational institutions
- **File Size**: 1.7MB
- **Format**: CSV with test acceptance flags

**Columns**:
- `org_name`: Institution name (canonical)
- `org_type`: Always "education" (filtered)
- `country`: Country name
- `TOEFL`: Boolean (TRUE/FALSE) - Accepts TOEFL
- `IELTS`: Boolean (TRUE/FALSE) - Accepts IELTS
- `PTE`: Boolean (TRUE/FALSE) - Accepts PTE Academic
- `Duolingo`: Boolean (TRUE/FALSE) - Accepts Duolingo English Test
- `city`: City location (when available)
- `state`: State/province (when available)
- `pin`: Additional location identifier

**Data Quality Metrics**:
- ✅ 35,269 raw records → 20,485 educational institutions (58% retention after filtering non-education orgs)
- ✅ 100% of records have org_name, org_type, and country
- ✅ 92% have city/state location data
- ✅ 100% have at least one test acceptance flag set to TRUE
- ✅ Ready for PostgreSQL import into `organizations` and `org_test_acceptance` tables

**Test Acceptance Distribution** (estimated):
- Organizations accepting 1 test: ~40% (8,200 orgs)
- Organizations accepting 2 tests: ~35% (7,200 orgs)
- Organizations accepting 3+ tests: ~25% (5,100 orgs)
- **Total test-org relationships**: ~45,000-50,000

**Status**: File ready for PostgreSQL database import. Next step: Run import script to populate production database.

**Scripts**:
- `stagehand-workflow/normalize_duolingo_names.py`
- `stagehand-workflow/normalize_pte_names.py`
- `stagehand-workflow/normalize_ielts_names.py`
- `stagehand-workflow/analyze_ielts_duplicates.py`

**Next Steps**:
- Cross-dataset fuzzy matching using Levenshtein distance (threshold: 85%)
- Country-based grouping to reduce false positive matches
- Manual review for ambiguous cases (e.g., "MIT" variants across countries)
- Expected output: ~25,000-28,000 unique organizations for database insertion

## Success Metrics

### Traffic Metrics
**Monthly Targets**:
- Month 1-3: Build to 100,000 monthly visitors
- Month 4-6: 500,000+ monthly visitors
- Quiz starts: 2% of visitors
- Quiz completions: 60% of starts

### Conversion Metrics
**Lead Generation**:
- 10,000+ leads/month by month 6
- Lead quality score: 70%+
- Partner click-through: 5%
- Email open rate: 25%+

### Revenue Metrics
**Financial Goals**:
- Month 1-3: Foundation building
- Month 4-6: $5,000-15,000/month
- Month 7-12: $20,000-40,000/month
- Year 2: $50,000+/month

**Revenue Sources**:
- Lead sales: 70% of revenue
- Affiliate commissions: 30% of revenue

## Technical Integration Approach

### Architecture: WordPress + FastAPI via AJAX (NO iframe)

**Frontend**: WordPress pages with standalone JavaScript quiz component
- Clean script tag inclusion: `<script src="https://cdn.testselector.com/quiz-app.js"></script>`
- Inline rendering on WordPress page (no iframe)
- Tailwind CSS for consistent styling
- Direct AJAX calls to FastAPI backend

**Backend**: FastAPI JSON API only (no HTML rendering)
- Pure JSON endpoints for quiz logic
- Session management via Redis
- Lead capture and validation
- Recommendation algorithm
- Partner course matching

**User Experience Flow**:
1. User lands on WordPress page (SEO-optimized content)
2. JavaScript quiz component loads inline
3. Each interaction calls FastAPI endpoint
4. Results render on same WordPress page
5. No iframe, no redirect, seamless experience

**Why This Approach**:
- ✅ Seamless UX (no iframe issues)
- ✅ Full styling control
- ✅ WordPress handles SEO/content
- ✅ FastAPI handles complex logic only
- ✅ Mobile-optimized
- ✅ Single domain experience

## MVP Scope (4 Weeks)

### Week 1: Foundation
- FastAPI JSON API endpoints
- Database schema with test versions
- Standalone JavaScript quiz component
- Tailwind CSS styling

### Week 2: Core Development
- Recommendation engine
- Lead capture wall (mandatory before results)
- Initial content creation (20 pages)
- WordPress page setup (script inclusion)

### Week 3: Integration
- Partner integrations (Galvanize, ETS)
- Email capture and CRM setup
- SEO optimization
- CDN setup for static assets

### Week 4: Polish & Launch
- Testing and bug fixes
- Performance optimization
- Analytics setup
- Production deployment

### Post-Launch Priorities
- Content expansion (20 articles/month)
- Additional partner onboarding
- A/B testing and optimization
- Geographic expansion

## Risks & Assumptions

### Technical Risks
- **Data source changes**: Multiple scraping strategies, manual backup
- **Performance issues**: Caching strategy, CDN implementation
- **Test format changes**: Version control system, monitoring

### Business Risks
- **Incomplete data**: Start with major markets, expand gradually
- **Partner dependencies**: Diversify revenue sources
- **SEO competition**: Focus on long-tail keywords, quality content

### Key Assumptions
- Users prefer quiz-based recommendations over lengthy articles
- Test preparation companies will pay for qualified leads
- SEO can achieve significant organic traffic within 6 months
- TOEFL format changes will drive search volume

### Data Collection Challenges
- University requirements change frequently [NEEDS ONGOING MONITORING]
- Immigration policies vary by country [NEEDS REGULAR UPDATES]
- Professional requirements are complex [NEEDS EXPERT VALIDATION]
- Test format changes require rapid response [NEEDS AUTOMATION]

---

This PRD provides a comprehensive foundation for building TestSelector.com with realistic scope, clear user personas, and actionable requirements. Areas marked as [TO BE RESEARCHED] indicate where data collection is needed during implementation.

---

## Marketing Strategy & Implementation

This section consolidates SEO strategy, homepage design, site architecture, branding, and implementation roadmap for v0.6 Homepage Redesign.

### Strategic Positioning

**Core Insight**: Traditional test comparison sites create anxiety by focusing on test features. TestSelector reduces anxiety by focusing on individual context.

**Emotional Framework**:
- **Competitor Approach** (PrepScholar): "Choose wrong and fail" - fear amplifier
- **Our Approach**: "There's a right test for YOUR situation" - confidence builder
- **Core Message**: "Stop researching. Start deciding. Your context matters more than test features."

**User Pain Points Addressed**:
1. Decision paralysis from information overload
2. Myth-based confusion ("TOEFL is for USA only")
3. Generic advice that ignores individual context
4. Weeks of research without clarity
5. Fear of making wrong choice

### SEO & Keyword Strategy

#### Primary Keyword Clusters

**1. Decision Queries (Highest Intent)**
```
- which english test should i take
- toefl vs ielts which is better
- ielts or toefl for [country]
- pte vs ielts vs toefl
- which english test is easier
- best english test for study abroad
```
**Positioning**: Context-dependent recommendations, not one-size-fits-all

**2. Fear-Based Queries (Emotional)**
```
- which english test is easiest
- hardest english test
- toefl or ielts easier for [nationality]
- can i pass [test] in 2 weeks
- cheapest english test
```
**Positioning**: Match test to YOUR strengths, not arbitrary difficulty

**3. Geographic Queries (Context-Specific)**
```
- english test for usa universities
- toefl or ielts for canada
- uk student visa english test
- australia immigration english test
- which test do german universities accept
```
**Positioning**: Requirements vary by institution, not just country

**4. Comparison Queries (Research Phase)**
```
- toefl vs ielts format
- ielts vs pte scoring
- duolingo vs toefl acceptance
- toefl ielts pte comparison
```
**Positioning**: Focus on match, not features

#### Competitive Differentiation

**PrepScholar Strategy** (What NOT to do):
- Creates anxiety ("no other factors matter")
- Drives to test prep upsell
- Authoritative but fear-inducing

**TestSelector Advantage**:
- Confidence-building, not fear-creating
- No test prep upsell bias
- Context-based matching
- 3-minute decision vs weeks of research
- Pure recommendation tool

### Homepage Design Specification

#### Section 1: Hero (Above Fold)

**Goal**: Acknowledge pain, promise relief, immediate action

**Content Structure**:
```
H1: "Confused About Which English Test to Take?"

Subhead: "You've read 10 comparison articles. Asked friends.
Checked university websites. And you're still not sure."

Value Proposition: "That's because test comparisons ignore
the most important factor: YOU. Your destination, your timeline,
your English strengths, your preferences."

CTA: "Find Your Test Match in 3 Minutes"
Trust Signal: "Join 10,000+ students who found clarity"
Reassurance: "No signup required. Free forever. Instant results."
```

**Design Elements**:
- Gradient text on H1 for visual impact
- Single prominent CTA button (warm orange #f59e0b)
- Trust signals without sales pressure
- Mobile-optimized layout

#### Section 2: Problem Framing

**Goal**: Validate frustration, establish authority through myth-busting

**4 Myth-Busting Cards**:
1. ❌ "TOEFL is for USA" → Reality: 95% of US universities accept both
2. ❌ "IELTS is easier" → Reality: Depends on YOUR English background
3. ❌ "Choose by destination" → Reality: Same country, different requirements
4. ❌ "Compare features first" → Reality: Your situation matters more

**Truth Statement**: "Context Matters More Than Test Features. That's why our quiz asks about YOUR destination, timeline, preferences, and institutional requirements."

#### Section 3: How It Works

**3-Step Process**:
1. Tell Us Your Situation (destination, timeline, program)
2. Share Your Preferences (format, speaking style, budget)
3. Get Your Match (personalized recommendation with reasoning)

**Time Commitment**: "Takes 3 minutes. Saves weeks of research."

#### Section 4: Differentiation

**4 Key Features**:
1. 🎯 **Context-Based Matching** - Recommendations specific to YOUR situation
2. 🏫 **Institution-Specific Data** - Real university requirements, not generalizations
3. 💰 **No Hidden Agenda** - Pure recommendation, no test prep upsell
4. ⚡ **Fast & Free** - 3 minutes, no signup, no spam

#### Section 5: Social Proof

**3 Testimonials Structure**:
- Include test taken + score achieved
- Focus on "clarity" and "confidence" outcomes
- Show diverse countries/backgrounds

**Stats Display**:
- 10,000+ students helped
- 3 min average completion time
- 85% report "very helpful"

#### Section 6: FAQ (SEO-Optimized)

**5 Questions with Schema Markup**:
1. Which English test is easiest? (contextual answer)
2. Is TOEFL harder than IELTS? (depends on test-taking style)
3. Do I need IELTS or TOEFL for [country]? (most accept both)
4. Can I switch tests if I fail? (yes, no penalty)
5. How long to prepare? (2-3 months typical)

**Implementation**: FAQPage schema for rich snippets

#### Section 7: Final CTA

**Conversion Push**:
- "Stop Researching. Start Deciding."
- Large prominent button
- Final reassurance: "Free • No signup • Instant results"

### Complete Site Architecture

#### Site Hierarchy
```
testselector.com/
├── / (Homepage)
├── /how-it-works/
├── /about/
├── /contact/
│
├── /test-guides/ (Pillar Content)
│   ├── /test-guides/toefl/
│   ├── /test-guides/ielts/
│   ├── /test-guides/pte/
│   └── /test-guides/duolingo/
│
├── /comparisons/ (Topic Cluster)
│   ├── /comparisons/toefl-vs-ielts/
│   ├── /comparisons/ielts-vs-pte/
│   ├── /comparisons/toefl-vs-pte/
│   ├── /comparisons/toefl-vs-duolingo/
│   ├── /comparisons/ielts-vs-duolingo/
│   └── /comparisons/pte-vs-duolingo/
│
├── /by-country/ (Geographic Targeting)
│   ├── /by-country/usa/
│   ├── /by-country/canada/
│   ├── /by-country/uk/
│   ├── /by-country/australia/
│   ├── /by-country/germany/
│   └── /by-country/new-zealand/
│
├── /blog/ (Content Marketing)
│   ├── /blog/test-prep-tips/
│   ├── /blog/study-abroad/
│   └── /blog/university-admissions/
│
├── /privacy-policy/
└── /terms-of-service/
```

#### Navigation Structure

**Header (Desktop)**:
```
[Logo] | How It Works | Test Guides | By Country | Blog | [Take Quiz CTA]
```

**Footer (4 Columns)**:
1. **Test Guides**: TOEFL, IELTS, PTE, Duolingo
2. **By Country**: USA, Canada, UK, Australia + View All
3. **Resources**: How It Works, Comparisons, Blog, About, Contact
4. **Legal**: Privacy Policy, Terms, Cookie Policy + Social Links

**Mobile**: Hamburger menu with quiz CTA sticky to bottom

#### Page Templates

**Test Guide Template** (4 pages):
```
H1: [TEST] Complete Guide 2025

Sections:
1. Quick Facts (duration, cost, validity, format)
2. Test Format Breakdown (R/W/L/S)
3. Scoring System
4. Where It's Accepted (countries, institutions)
5. Pros & Cons
6. Who Should Take [TEST]?
7. How to Prepare
8. Registration & Test Dates
9. FAQs (5-7 test-specific questions)

CTA: "Not Sure if [TEST] is Right for You? Take Our Quiz"
```

**Comparison Template** (6 pages):
```
H1: [TEST A] vs [TEST B]: Which Should You Take in 2025?

Sections:
1. Quick Comparison Table
2. Key Differences
3. [TEST A] is Better If...
4. [TEST B] is Better If...
5. Which is Easier? (contextual answer)
6. Cost Comparison
7. Prep Time Comparison
8. Real Student Experiences
9. Making Your Decision

CTA: "Still Unsure? Our Quiz Considers Your Specific Situation"
```

**Country Guide Template** (6+ pages):
```
H1: Which English Test for [COUNTRY] Universities in 2025?

Sections:
1. Quick Answer
2. Accepted Tests in [COUNTRY]
3. University Requirements (top 10 table)
4. Most Popular Test Among Applicants
5. Test Availability in [COUNTRY]
6. Visa & Immigration Considerations
7. Cost Considerations (local currency)
8. Prep Resources Available
9. Student Success Stories
10. Making Your Choice

CTA: "Get Personalized Recommendation for [COUNTRY] Applications"
```

### Brand Identity Specifications

#### Logo Design Concepts

**Option 1: Compass + Checkmark** (Recommended)
- Circular compass with 4 cardinal points (representing 4 major tests)
- Center needle pointing to checkmark (confidence in choice)
- Symbolism: Navigation → Right choice

**Option 2: Path + Destination**
- Dotted path with multiple routes leading to checkmark
- Symbolism: Journey to decision → Confident outcome

**Option 3: Letter "T" + Checkmark**
- Stylized monogram with integrated checkmark
- Clean, geometric, works at small sizes

**Design Requirements**:
- 2-3 colors maximum
- Readable at 16px (favicon size)
- Scalable vector format
- Works in grayscale

#### Color Palette

**UPDATED - October 2025** (Extracted from Logo Design)

**Primary Brand Colors**:
- **Primary Blue** (Dark Navy): `#222f40` - Main brand color from logo compass and text
  - Use for: Headers, primary buttons, navigation, footer backgrounds
  - Conveys: Trust, professionalism, confidence, stability
- **Primary Dark**: `#1a2430` - Darker shade for hover states and depth
- **Primary Light**: `#2d3f56` - Lighter shade for subtle backgrounds and cards

**Accent & Action Colors**:
- **Accent Blue** (Bright): `#3498db` - For CTAs, links, and interactive elements
  - Use for: "Take Quiz" buttons, primary CTAs, active states
  - Conveys: Energy, action, clarity
- **Success Green**: `#27ae60` - For success messages, positive feedback
  - Use for: Completion states, confirmations, success banners
- **Warning Orange**: `#f39c12` - For warnings and attention-grabbing elements
  - Use for: Important notices, highlighted information
- **Danger Red**: `#e74c3c` - For errors and critical warnings
  - Use for: Error messages, required field indicators

**Neutral Colors** (Grays for backgrounds and text):
- **Neutral 50**: `#f8f9fa` - Very light backgrounds
- **Neutral 100**: `#e9ecef` - Light backgrounds, subtle borders
- **Neutral 200**: `#dee2e6` - Borders, dividers
- **Neutral 600**: `#6c757d` - Secondary text, muted content
- **Neutral 800**: `#343a40` - Primary text, headings
- **Neutral 900**: `#212529` - Very dark text for high contrast

**Usage Guidelines**:
```css
/* Primary Brand Application */
.header, .footer { background: #222f40; }
.btn-primary { background: #3498db; }
.btn-primary:hover { background: #2980b9; }

/* Text Hierarchy */
h1, h2, h3 { color: #222f40; }
body { color: #343a40; }
.text-muted { color: #6c757d; }

/* Backgrounds */
.hero-section { background: linear-gradient(135deg, #222f40 0%, #2d3f56 100%); }
.card { background: #ffffff; border: 1px solid #dee2e6; }
.section-alt { background: #f8f9fa; }
```

**Color Accessibility**:
- All text/background combinations meet WCAG AA standards (4.5:1 contrast minimum)
- Primary Blue (#222f40) on white: 12.5:1 contrast ✓
- Accent Blue (#3498db) on white: 3.4:1 (use for large text/buttons only)
- Neutral 800 (#343a40) on white: 11.6:1 contrast ✓
- Background Gray: #f9fafb (page backgrounds)

#### Typography

**Headings**: Inter Bold or Poppins SemiBold
**Body**: Inter Regular
**Size Scale**: 16px base, 1.25 ratio

**Hierarchy**:
- H1: 48px (hero headlines)
- H2: 36px (section headers)
- H3: 30px (subsections)
- Body Large: 18px (intro paragraphs)
- Body Normal: 16px (standard text)

#### Favicon Requirements

**Sizes Needed**:
- 16x16px (browser tab)
- 32x32px (high-res tab)
- 48x48px (Windows)
- 180x180px (Apple touch)
- 192x192px (Android)
- 512x512px (high-res)

**Implementation**:
```html
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" sizes="16x16" href="/favicon-16x16.png">
<link rel="icon" sizes="32x32" href="/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="icon" sizes="192x192" href="/android-chrome-192x192.png">
<link rel="manifest" href="/site.webmanifest">
```

### Technical SEO Requirements

#### On-Page Optimization

**Every Page Must Have**:
1. Unique meta title (50-60 characters)
2. Unique meta description (150-160 characters)
3. H1 tag (one per page, keyword-focused)
4. Proper heading hierarchy (H1 > H2 > H3)
5. Alt text for all images
6. 3-5 contextual internal links
7. Schema markup (where applicable)
8. Canonical URL

#### Schema Markup by Page Type

- **Homepage**: Organization schema
- **Test Guides**: Article schema
- **Comparisons**: Article schema
- **FAQ Sections**: FAQPage schema
- **Blog Posts**: Article + Author schema
- **All Pages**: BreadcrumbList schema

#### Core Web Vitals Targets

- **LCP** (Largest Contentful Paint): <2.5 seconds
- **FID** (First Input Delay): <100 milliseconds
- **CLS** (Cumulative Layout Shift): <0.1

#### Optimization Techniques

- Image lazy loading
- WebP format for images
- Minified CSS/JS
- CDN for static assets (CloudFlare)
- Browser caching
- Gzip compression

### Internal Linking Strategy

**Homepage Links To**:
- How It Works
- All 4 test guides
- Primary comparison (TOEFL vs IELTS)
- Top 3 country guides (USA, Canada, UK)

**Test Guide Pages Link To**:
- 2-3 related comparison pages
- 3-4 country guides where test is popular
- How It Works
- Quiz CTA

**Comparison Pages Link To**:
- Both test guides being compared
- Relevant country guides
- Quiz CTA

**Country Pages Link To**:
- Test guides for accepted tests
- Relevant comparison pages
- Quiz CTA

**Link Anchor Text Rules**:
- Natural language, not exact match keywords
- Descriptive ("learn more about TOEFL" not "click here")
- Varied (don't repeat same anchor text)

### Content Calendar (First 30 Days)

#### Week 1: Foundation
1. Homepage redesign
2. How It Works page
3. About page
4. Contact page
5. Update Privacy/Terms pages

#### Week 2: Core Content
6. All 4 test guide pages (TOEFL, IELTS, PTE, Duolingo)
7. Primary comparison page (TOEFL vs IELTS)
8. Top 3 country pages (USA, Canada, UK)

#### Week 3: SEO Expansion
9. Remaining 5 comparison pages
10. Additional 3 country pages
11. Blog setup + 5 initial posts

#### Week 4: Optimization
12. Internal linking optimization
13. Schema markup implementation
14. Performance optimization
15. Analytics setup
16. A/B testing framework

### Implementation Roadmap

#### Phase 1: Design & Branding (Days 1-2)

**Logo Creation**:
- [ ] Hire designer on Fiverr/99designs OR use Looka.com ($50-200)
- [ ] Create 3 logo concepts
- [ ] Select final design
- [ ] Export all required formats (SVG, PNG multiple sizes)
- [ ] Create logo variations (full color, white, black, monochrome)

**Favicon Generation**:
- [ ] Create simplified icon version
- [ ] Generate all sizes: 16x16, 32x32, 48x48, 180x180, 192x192, 512x512
- [ ] Create .ico multi-resolution file
- [ ] Create site.webmanifest
- [ ] Test on multiple browsers

**Brand Assets**:
- [ ] Document color palette in WordPress
- [ ] Create reusable CSS components
- [ ] Set up typography scale

#### Phase 2: Content Creation (Days 2-4)

**Homepage Sections**:
- [ ] Section 1: Hero section copy (H1, subhead, value prop, CTA)
- [ ] Section 2: Myth-busting cards (4 myths with reality statements)
- [ ] Section 3: How It Works (3 steps, time commitment)
- [ ] Section 4: Differentiation (4 features)
- [ ] Section 5: Social proof (3 testimonials, stats)
- [ ] Section 6: FAQ (5 questions with schema markup)
- [ ] Section 7: Final CTA (conversion push)

**Test Guide Pages** (4 pages):
- [ ] TOEFL Guide (/test-guides/toefl/)
- [ ] IELTS Guide (/test-guides/ielts/)
- [ ] PTE Guide (/test-guides/pte/)
- [ ] Duolingo Guide (/test-guides/duolingo/)

Each guide includes: Quick facts, format breakdown, scoring, acceptance data, pros/cons, who should take, preparation guidance, registration info, FAQs, CTA to quiz

**Supporting Pages**:
- [ ] How It Works (/how-it-works/)
- [ ] About (/about/)
- [ ] Contact (/contact/)
- [ ] Review Privacy Policy
- [ ] Review Terms of Service

#### Phase 3: WordPress Implementation (Days 4-6)

**Setup**:
- [ ] Upload logo to WordPress media library
- [ ] Upload favicon files to WordPress root
- [ ] Add favicon HTML tags to header
- [ ] Update site title and tagline
- [ ] Configure permalink structure

**Homepage Build**:
- [ ] Create new WordPress page "Homepage v2"
- [ ] Assign custom blank template
- [ ] Build all 7 sections using Gutenberg HTML blocks
- [ ] Implement Tailwind CSS styling
- [ ] Test mobile responsiveness
- [ ] Test on 3+ browsers

**Test Guide Pages Build**:
- [ ] Create 4 pages with custom blank template
- [ ] Build consistent structure across all pages
- [ ] Add CTAs linking to quiz
- [ ] Implement internal linking
- [ ] Add breadcrumbs

**CSS Styling**:
- [ ] Mobile-first responsive design
- [ ] Hero section styling (gradient text, button)
- [ ] Myth-busting cards
- [ ] Testimonial cards
- [ ] FAQ accordion
- [ ] Test on mobile devices (iPhone, Android)
- [ ] Test on tablets (iPad)
- [ ] Test on desktop (Chrome, Firefox, Safari)

#### Phase 4: SEO Implementation (Day 6)

**Technical SEO**:
- [ ] Write unique meta titles (50-60 chars)
- [ ] Write unique meta descriptions (150-160 chars)
- [ ] Verify H1 tags (one per page)
- [ ] Implement heading hierarchy
- [ ] Add alt text to all images
- [ ] Create XML sitemap
- [ ] Submit to Google Search Console
- [ ] Submit to Bing Webmaster Tools

**Schema Markup**:
- [ ] Organization schema (homepage)
- [ ] FAQPage schema (FAQ section)
- [ ] Article schema (test guides)
- [ ] BreadcrumbList schema (all pages)
- [ ] Test with Google Rich Results Test

**Internal Linking**:
- [ ] Link homepage to all test guides
- [ ] Cross-link between test guides
- [ ] Link test guides back to homepage
- [ ] Create 3-5 contextual links per page
- [ ] Vary anchor text naturally

#### Phase 5: Analytics & Testing (Day 6-7)

**Analytics Setup**:
- [ ] Install Google Analytics 4
- [ ] Set up Google Search Console
- [ ] Configure conversion tracking (quiz start, completion)
- [ ] Set up event tracking (button clicks, scroll depth)
- [ ] Create custom dashboard

**Testing & QA**:
- [ ] Test all CTAs link correctly
- [ ] Test all internal links work
- [ ] Test mobile navigation
- [ ] Test quiz button opens correctly
- [ ] Test on 3+ browsers
- [ ] Run Google PageSpeed Insights (target >90 mobile)
- [ ] Verify Core Web Vitals
- [ ] Verify all meta tags
- [ ] Verify schema markup validates
- [ ] Check mobile-friendliness
- [ ] Verify canonical URLs
- [ ] Check for broken links

#### Phase 6: Deployment (Day 7)

**Pre-Launch**:
- [ ] Backup current WordPress site
- [ ] Set new homepage as site front page
- [ ] Update navigation menus
- [ ] Clear all caches
- [ ] Final content review

**Launch**:
- [ ] Deploy new homepage
- [ ] Deploy test guide pages
- [ ] Update navigation
- [ ] Monitor analytics for issues
- [ ] Monitor error logs

**Post-Launch Monitoring (48 hours)**:
- [ ] Monitor homepage traffic
- [ ] Monitor quiz start rate (target: 60%)
- [ ] Check bounce rate (target: <40%)
- [ ] Monitor Core Web Vitals
- [ ] Check for console errors

### Success Metrics

#### Primary KPIs (Week 1)
- **Quiz Start Rate**: 60% of homepage visitors
- **Bounce Rate**: <40%
- **Page Load Time**: <3 seconds
- **Mobile Score**: >90 (PageSpeed Insights)
- **Time on Page**: 2+ minutes average

#### SEO Metrics (Month 1-3)
- **Organic Traffic**: 10,000/month by Month 3
- **Keyword Rankings**: Top 10 for primary terms by Month 3
- **Quiz Completion Rate**: 80% of starters
- **Lead Capture Rate**: 60% of completers

#### Tracking Setup
- Google Search Console
- Google Analytics 4
- Conversion tracking for quiz funnel
- Heatmaps (Hotjar or similar)

### Resources Required

**Week 1 Budget**:
- Designer: $50-200 (logo + favicon)
- Time: 40-50 hours (design, content, development, testing)
- Tools: WordPress, Yoast/RankMath, Google Analytics

**Ongoing (Optional)**:
- SEO Tools: Ahrefs or SEMrush ($99-199/month) for keyword volumes
- Email Service: SendGrid ($15-50/month)
- CDN: CloudFlare (free tier)

### Maintenance Plan

**Weekly Tasks**:
- Monitor quiz completion rates
- Check for broken links
- Review analytics
- Respond to contact forms

**Monthly Tasks**:
- Update test guide pages
- Add 4-5 new blog posts
- Review country requirement changes
- Optimize top landing pages

**Quarterly Tasks**:
- Comprehensive SEO audit
- Competitor analysis update
- Test new page templates
- User feedback implementation

### Key Differentiators

**Competitive Advantages**:
1. **Interactive Tool**: Quiz provides unique engagement signal for SEO
2. **Context-Based**: Addresses individual situations, not generic advice
3. **Emotional Positioning**: Confidence-building vs fear-inducing
4. **Fast Decision**: "3 minutes" vs "research for weeks"
5. **No Test Prep Upsell**: Pure recommendation tool (trust signal)

**Why This Will Work**:
- User pain point (decision paralysis) is real and underserved
- PrepScholar creates anxiety; we reduce it
- Clear value prop: Context-dependent, not one-size-fits-all
- Low friction: Free, no signup, instant results
- Trust building: Transparent, no commercial bias

---

## Next Steps: Execute Week 1

**Day 1**: Start with logo creation (Fiverr/99designs or Looka.com). All other work flows from the brand identity.

All strategic planning is complete. The homepage structure, SEO strategy, site architecture, and brand specifications are ready for immediate execution according to TASKS.md v0.6 timeline.
