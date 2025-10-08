# TestSelector.com Product Requirements Document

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
- **Secondary**: Affiliate commissions from partner course sales (20-30% commission from Galvanize, flat fee from ETS)
- **Projected**: $10K+ monthly revenue by month 6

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

**US-2.2**: As a Graduate School Applicant, I want recommendations to consider the new TOEFL format (January 2025) so that I receive current and accurate advice.
- **Acceptance Criteria**:
  - TOEFL recommendations reference 2025 format changes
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
1. Primary Goal (Study abroad, Immigration, Professional certification)
2. Target Location (15 countries with tier-based prioritization)
3. Timeline (Immediate, 1-3 months, 3-6 months, 6+ months)
4. Degree Level/Visa Type/Profession (conditional based on goal)
5. Specific Institution/Program (optional)
6. Budget Considerations (optional)
7. Test Format Preference (computer vs paper)
8. Previous Test Experience (optional)
9. **LEAD CAPTURE WALL** (Email + Mobile required)
10. **RESULTS PAGE** (Recommendations + Partner Links)

### Recommendation Engine Architecture
**Intelligent Four-Stage System**:

The TestSelector recommendation engine employs a sophisticated four-component architecture that transforms user inputs into personalized, data-backed test recommendations:

**1. User Profile Builder**
- **Captures**: User type (student, professional, immigrant), study destination, purpose, preferences, budget, timeline, and English comfort level
- **Validates**: Input consistency and completeness before processing
- **Structures**: Profile data into standardized format for downstream processing
- **Stores**: Profile in session for real-time recommendations and in database for future personalization

**2. Feature Matcher**
- **Analyzes**: User preferences against 4 major English test attributes (TOEFL, IELTS, PTE, Duolingo)
- **Filters**: Tests by eligibility (e.g., IELTS UKVI for UK immigration, OET for healthcare professionals)
- **Maps**: User requirements to test capabilities (computer vs paper format, score validity periods, test center availability)
- **Generates**: Candidate test list with initial suitability flags

**3. Scoring Algorithm**
- **Computes**: Multi-dimensional suitability scores per test based on:
  - **Coverage Score** (40% weight): Percentage of target institutions accepting the test
  - **Eligibility Score** (25% weight): Immigration point optimization or visa acceptance
  - **Speed Score** (15% weight): Results turnaround time vs user timeline
  - **Cost Score** (10% weight): Test fees vs stated budget
  - **Difficulty Score** (5% weight): Test difficulty vs user English level
  - **Format Score** (5% weight): Match between test format and user preference
- **Normalizes**: All scores to 0-100 scale for fair comparison
- **Calculates**: Weighted composite score for each candidate test

**4. Ranking & Filtering Engine**
- **Ranks**: Tests by composite score (highest to lowest)
- **Generates**: Transparent rationale for each recommendation (e.g., "IELTS Academic recommended because 95% of UK universities accept it, meets your 3-month timeline, and offers both computer and paper formats")
- **Applies**: Optional user filters (max cost, visa eligibility only, test mode preference)
- **Optimizes**: Partner course matching for top-ranked tests
- **Returns**: Final ranked list (typically 2-3 tests) with detailed reasoning and integrated partner offerings

**Recommendation Output**:
- Primary recommendation with confidence score (0-100%)
- Secondary alternatives with comparative rationale
- Transparent scoring breakdown showing why each test was selected
- Integrated partner links and courses:
  - "Top Recommended Courses" section
  - Partner course cards with pricing and features
  - "Exclusive Offer" badges for special discounts
  - Direct enrollment CTAs ("Start Free Trial", "Get 20% Off")
- Clear next steps with partner solutions
- Timeline recommendations for test registration and preparation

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
- **Galvanize Test Prep** (20-30% commission on TOEFL/IELTS courses)
- **ETS** (Flat fee per TOEFL registration with discount code)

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
- 95% lead capture rate (mandatory before results)
- 100% email + mobile capture (required fields)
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

## Data Requirements & Unified Database Architecture

### Centralized Acceptance Matrix
TestSelector.com employs a **unified database architecture** that combines acceptance data from all four major English language tests into a single, normalized data model. This centralized acceptance matrix enables powerful cross-test comparisons, personalized recommendations, and comprehensive coverage analysis.

**Core Database Schema**:

**1. Organizations Table** (Canonical Institution Database)
- **Purpose**: Single source of truth for all accepting institutions
- **Sources**: Merged from TOEFL, IELTS, PTE, and Duolingo datasets
- **Categorization**: Each organization classified as:
  - `university` - Higher education institutions (14,749 from TOEFL, 4,018 from Duolingo)
  - `government_body` - Immigration and visa authorities
  - `employer` - Corporate organizations requiring English proficiency
  - `professional_body` - Licensing and regulatory organizations (medical, engineering, etc.)
- **Deduplication**: Fuzzy matching and normalization across all test datasets
- **Fields**: org_id, canonical_name, org_type, country, region, website, verified_status

**2. Tests Table** (Test Metadata)
- **Coverage**: TOEFL, IELTS, PTE Academic, Duolingo English Test
- **Attributes per Test**:
  - Test name and variants (Academic, General, UKVI, etc.)
  - Delivery modes (Computer, Paper, Home Edition)
  - Cost per country (15 target markets)
  - Result turnaround time (24 hours - 2 weeks)
  - Score validity period (typically 2 years)
  - Score range and band mapping
  - Format change tracking (TOEFL Jan 2025)

**3. Org_Test_Acceptance Table** (Many-to-Many Bridge)
- **Purpose**: Acceptance matrix connecting organizations to tests
- **Relationship**: organizations ↔ tests (many-to-many)
- **Fields**: acceptance_id, org_id, test_id, acceptance_status, minimum_score, program_specific, last_verified
- **Coverage**: ~18,767+ organization-test relationships (growing)
- **Enables**: Coverage scoring, institutional filtering, test comparison

**4. Test_Criteria Table** (Qualitative Properties)
- **One-to-one** with tests table
- **Attributes**:
  - Difficulty level (beginner-friendly to advanced)
  - Suitability scores (students: 95%, professionals: 80%, immigrants: 90%)
  - Speaking mode (live examiner vs computer)
  - Test duration and section breakdown
  - Preparation time typically required
  - Scoring transparency and predictability
- **Powers**: Feature matching in recommendation engine

**5. Visa_Rules Table** (Immigration Eligibility)
- **Purpose**: Country and visa-specific test acceptance rules
- **Fields**: country, visa_type, accepted_tests[], minimum_scores, point_values, special_requirements
- **Coverage**: 15 target countries × multiple visa types
- **Enables**: Eligibility filtering, immigration point optimization

**6. User_Profiles Table** (Quiz Data Capture)
- **Linked to**: quiz_sessions and leads tables
- **Fields**: user_id, goal_type, destination_country, program_type, timeline, budget, preferences, english_level
- **Purpose**: Powers personalized recommendations and analytics

**7. Recommendations Table** (Results & Analytics)
- **Linked to**: user_profiles (one-to-many)
- **Fields**: recommendation_id, user_id, ranked_tests[], confidence_scores[], rationale[], partner_courses_matched[], created_at
- **Purpose**: Stores recommendation history, enables personalization, tracks accuracy

**8. Integration_Partners Table** (CRM & Analytics)
- **Partners**: Galvanize (sister company), ETS, future prep providers
- **Fields**: partner_id, partner_name, api_endpoint, commission_structure, tracking_config
- **Integrations**: CRM (lead handoff), analytics (conversion tracking), partner APIs

**Data Collection Status**:

✅ **TOEFL Data Collection (COMPLETED)**
- **Source**: ETS official destination search database
- **Records Collected**: 15,147 total (14,749 successful validations)
- **Success Rate**: 97.4%
- **Data Fields**: DI Code, Organization Name, Type, Country, Official ETS Name
- **Technology**: Playwright web scraper with batch processing
- **Output Files**:
  - outputs/toefl_di_programs_fy26_successful.csv (1.4M)
  - outputs/toefl_di_programs_fy26_failed.csv (26K)
- **Coverage**: Global institutions accepting TOEFL scores
- **Update Frequency**: Quarterly (scrapers in stagehand-workflow/)

✅ **Duolingo Data Collection (COMPLETED)**
- **Source**: englishtest.duolingo.com/test_takers/accepting_institutions
- **Records Collected**: 4,018 unique institutions
- **Success Rate**: 100% (all 403 pages scraped)
- **Data Fields**: Organization Name, Location/Country
- **Technology**: Playwright-based pagination scraper
- **Output Files**:
  - outputs/duolingo_orgs_canonical.csv (4,018 deduplicated records)
  - outputs/mappings/duolingo_orgs_raw.jsonl, .csv
- **Execution Time**: 44.8 minutes (403 pages)
- **Coverage**: Global universities accepting Duolingo English Test

✅ **IELTS Data Collection (COMPLETED)**
- **Source**: ielts.org/take-a-test/why-choose-ielts/who-accepts-ielts
- **Records Collected**: 12,608 unique organizations
- **Success Rate**: 100% (all 1,577 pages scraped)
- **Data Fields**: Organization Name, Organization Type, Location/Country
- **Technology**: Playwright-based pagination scraper (8 cards per page)
- **Output Files**:
  - outputs/ielts_orgs_canonical.csv (12,608 deduplicated records)
  - outputs/mappings/ielts_orgs_raw.jsonl, .csv
- **Coverage**: Global institutions accepting IELTS (Education, Employer, Government)
- **Scraper**: scripts/ielts_scrape_who_accepts.py

✅ **PTE Academic Data Collection (COMPLETED)**
- **Source**: PTE Academic accepting institutions database
- **Records Collected**: 3,894 organizations
- **Data Fields**: Organization Name, Type, Location
- **Output Files**:
  - outputs/pte_organizations.csv (3,894 records)
- **Coverage**: Global institutions accepting PTE Academic (AUS, GBR, USA, CAN, FIN, NZL, etc.)

### ETL Pipeline for Unified Database
**Merge & Normalization Process**:
1. **Organization Deduplication**: Fuzzy matching across all 4 test datasets (TOEFL 14,749 + IELTS 12,608 + Duolingo 4,018 + PTE 3,894 = **~35,269 total records**)
2. **Canonical Naming**: Standardize institution names, resolve aliases
3. **Categorization**: Classify each organization into university, government_body, employer, professional_body
4. **Relationship Mapping**: Populate org_test_acceptance bridge table
5. **Data Validation**: Verify country codes, eliminate invalid records
6. **Freshness Tracking**: Timestamp last_verified for quarterly updates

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

## MVP Scope (4 Weeks)

### Week 1: Foundation
- Database schema with test versions
- Data collection infrastructure
- Basic quiz flow implementation

### Week 2: Core Development
- Recommendation engine
- WordPress plugin development
- Initial content creation (20 pages)

### Week 3: Integration
- Partner integrations (Galvanize, ETS)
- Email capture and CRM setup
- SEO optimization

### Week 4: Polish & Launch
- Testing and bug fixes
- Performance optimization
- Analytics setup
- Production deployment

## Post-Launch Priorities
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

## Data Collection Challenges
- University requirements change frequently [NEEDS ONGOING MONITORING]
- Immigration policies vary by country [NEEDS REGULAR UPDATES]
- Professional requirements are complex [NEEDS EXPERT VALIDATION]
- Test format changes require rapid response [NEEDS AUTOMATION]

---

This PRD provides a comprehensive foundation for building TestSelector.com with realistic scope, clear user personas, and actionable requirements. Areas marked as [TO BE RESEARCHED] indicate where data collection is needed during implementation.