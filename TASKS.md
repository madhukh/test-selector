# Tasks Checklist - TestSelector.com
# Living Document - Last Updated: 2025-11-04

## Table of Contents

1. [Version Strategy](#-version-strategy)
   - v0.6 - Homepage Redesign & SEO Foundation
   - v0.7 - Quiz Backend Refactor
   - v1.0 - Production MVP
   - v1.5 - Lead Quality Enhancement
   - v2.0 - Partner Integration

2. [v0.6 Homepage Redesign & SEO Foundation](#v06-homepage-redesign--seo-foundation-week-1)
   - Design & Branding (Logo, Favicon, Brand Assets)
   - Content Creation (Homepage, Test Guides, Supporting Pages)
   - Technical Implementation (WordPress Setup, Homepage Build, CSS)
   - SEO Implementation (Technical SEO, Schema Markup, Internal Linking)
   - Analytics Setup
   - Testing & QA
   - Deployment

3. [v0.7 Quiz Backend Refactor](#v07-quiz-backend-refactor-week-2)
   - Backend API Refactor
   - Frontend Quiz Component
   - Infrastructure

4. [v1.0 Production MVP](#v10-production-mvp-weeks-3-4)
   - Infrastructure & Database
   - Real Data Collection
   - Three Use Case Implementation
   - Basic Galvanize Integration

5. [Data Collection & ETL Pipeline](#data-collection--etl-pipeline-from-featureimprovements)
   - Data Collection Infrastructure (35,269 institutions - ALL COMPLETED)
   - ETL Pipeline Implementation (IN PROGRESS)
   - Data Quality Achievements

6. [Strategy Documents Created](#strategy-documents-created--complete)
   - Planning Documents
   - Key Insights from Research
   - Strategic Decisions

7. [Completed Work (Earlier Versions)](#completed-work-earlier-versions)
   - AWS Infrastructure
   - WordPress Setup
   - Version Control
   - Project Cleanup (November 4, 2025)

8. [Notes](#notes)
   - Current Focus
   - Key Deliverables
   - Success Metrics
   - Next Week Plans

---

## 🎯 VERSION STRATEGY

### v0.6 - Homepage Redesign & SEO Foundation (🚧 ACTIVE - NEW)
**Goal**: Transform homepage from static test comparison to anxiety-reducing decision tool
**Timeline**: Week 1 (7 days)
**Status**: 40% complete (WordPress infrastructure complete, branding assets created)
**Deliverables**: Redesigned homepage, 4 test guide pages, SEO foundation

### v0.7 - Quiz Backend Refactor (📋 NEXT)
**Goal**: FastAPI JSON-only API, no HTML rendering
**Timeline**: Week 2
**Status**: Not started

### v1.0 - Production MVP (🚧 IN PROGRESS)
**Goal**: Real leads with real data for 3 use cases
**Timeline**: Weeks 3-4
**Status**: ~20% complete

### v1.5 - Lead Quality Enhancement (📋 PLANNED)
**Goal**: Zoho CRM integration, lead scoring, email sequences
**Timeline**: Week 5-6

### v2.0 - Partner Integration (📋 FUTURE)
**Goal**: Dynamic Galvanize API, commission tracking, WhatsApp campaigns
**Timeline**: Month 2

---

## v0.6 HOMEPAGE REDESIGN & SEO FOUNDATION (WEEK 1)

### 🎨 Design & Branding
**Reference**: See LOGO_FAVICON_SPECS.md

#### Logo Creation
- [x] **Day 1**: Use Updated_Logo.jpg provided by user
- [x] Generate logo variants (header versions at multiple sizes)
- [x] Export all required formats (PNG at multiple sizes)
- [x] Upload logo to WordPress media library
- [x] Location: `test-selector/assets/`
  - Updated_Logo.jpg (source: 1392x752px)
  - logo-header.png (300x65px)
  - logo-header@2x.png (600x130px)

#### Favicon Generation
- [x] Create compass-only favicon from Updated_Logo.jpg
- [x] Generate 192x192 PNG favicon
- [x] Upload to WordPress and set as site icon
- [x] Test favicon on multiple browsers
- [x] Location: `assets/favicon.jpeg` converted to `favicon-192x192.png`

#### Brand Assets
- [x] Document color palette extracted from logo
- [x] Primary: #222f40 (dark navy blue)
- [x] Accent: #3498db (bright blue for CTAs)
- [x] Success: #27ae60 (green)
- [x] Neutrals: #f8f9fa, #dee2e6, #6c757d
- [x] Updated PRODUCT_REQUIREMENTS_DOCUMENT.md with complete palette
- [ ] Create reusable CSS components (buttons, cards, sections)
- [ ] Set up typography scale
- [ ] Create brand guidelines PDF for future reference

### 📝 Content Creation
**Reference**: See HOMEPAGE_REDESIGN_PLAN.md

#### Homepage Content (Day 2-3)
- [x] **Section 1**: Write hero section copy ✅ DEPLOYED
  - H1: "Confused About Which English Test to Take?"
  - Subhead acknowledging research fatigue
  - Value prop emphasizing "YOU" factor
  - Primary CTA: "Start Your Quiz"
  - Template: `wordpress-setup/templates/homepage/home.html`

- [x] **Section 2**: Write "Why You're Still Confused" section ✅ DEPLOYED
  - 4 myth-busting cards in 2x2 grid layout
  - Myths: TOEFL for USA, IELTS easier, scores predictable, tests interchangeable
  - Reality statements with equal visual prominence
  - Honest messaging about context mattering

- [x] **Section 3**: Write "How It Works" section ✅ DEPLOYED
  - 3 steps: Tell Us About Your Plans, Answer Quick Questions, Get Your Match
  - 2-minute completion messaging
  - Secondary CTA

- [x] **Section 4**: Write differentiation section ✅ DEPLOYED
  - 4 features: Smart Recommendations, Real Success Stories, Honest Recommendations, Completely Free
  - Benefit-focused copy with honest partner disclosure

- [x] **Section 5**: Write social proof section ✅ DEPLOYED
  - 3 testimonials (realistic, specific, diverse situations)
  - Stats: 10,000+ recommendations, 5-minute average, trusted guidance
  - Final CTA

- [x] **Section 6**: Write FAQ section ✅ DEPLOYED
  - 5 questions with collapsible answers
  - "Which test is easiest?" (contextual answer)
  - "Do I need to sign up?" (email for results)
  - "Can I change tests?" (yes, anytime)
  - "How long does it take?" (2 minutes)
  - "What if I'm still unsure?" (personalized roadmap)

- [x] **Section 7**: Write final CTA section ✅ DEPLOYED
  - "Stop Comparing Tests. Start Your Journey."
  - 2-minute timeframe emphasis
  - Large gradient button with hover effects

#### Test Guide Pages (Day 3-4)
**Reference**: See SITE_ARCHITECTURE.md - Test Guide Template

- [x] **TOEFL Guide** (/toefl-guide/) ✅ DEPLOYED (Page ID: 136)
  - 9-section structure with complete information
  - Quick facts: 3 hours, $245, 2-year validity, computer-based
  - Format breakdown: Reading, Listening, Speaking, Writing sections
  - Scoring: 0-120 scale with university requirements
  - Acceptance: 12,000+ institutions, USA/Canada emphasis
  - Pros & cons: 5 each with detailed explanations
  - Who should take: 6 student profiles
  - FAQs: 5 questions with collapsible answers
  - Template: `wordpress-setup/templates/test-guides/toefl.html`

- [x] **IELTS Guide** (/ielts-guide/) ✅ DEPLOYED (Page ID: 137)
  - Same 9-section structure
  - Academic vs General Training distinction explained
  - Face-to-face speaking format emphasized
  - Band score system (0-9 scale) with conversions
  - British Council vs IDP information included
  - UK/Australia/Europe acceptance focus
  - Template: `wordpress-setup/templates/test-guides/ielts.html`

- [x] **PTE Guide** (/pte-guide/) ✅ DEPLOYED (Page ID: 138)
  - Same 9-section structure
  - AI scoring emphasis throughout
  - 48-hour results highlighted (fastest turnaround)
  - 10-90 scoring scale explained
  - Acceptance at 3,000+ institutions
  - Australia/UK market positioning
  - Template: `wordpress-setup/templates/test-guides/pte.html`

- [x] **Duolingo Guide** (/duolingo-guide/) ✅ DEPLOYED (Page ID: 140)
  - Same 9-section structure
  - At-home convenience emphasized
  - Price advantage: $59 vs $200+ highlighted
  - 1-hour test duration (shortest option)
  - Growing acceptance: 5,000+ institutions
  - 10-160 scoring scale with conversions
  - Template: `wordpress-setup/templates/test-guides/duolingo.html`

#### Supporting Pages
- [x] **How It Works** (/how-it-works/) - ✅ DEPLOYED (Page ID: 168, Oct 9, 2025)
  - 3-step process section with numbered cards
  - Why TestSelector section with 4 key benefits
  - Transparency section about email collection and partner courses
  - Template: `wordpress-setup/templates/supporting-pages/how-it-works.html`
- [x] **About** (/about/) - ✅ DEPLOYED (Page ID: 170, Oct 9, 2025)
  - Mission statement and origin story
  - Values section (3 core principles)
  - "What We're Not" section for transparency
  - Team section highlighting Galvanize background
  - Template: `wordpress-setup/templates/supporting-pages/about.html`
- [x] **Contact** (/contact/) - ✅ DEPLOYED (Page ID: 172, Oct 9, 2025)
  - Contact information by department (4 email addresses)
  - FAQ section with common questions
  - Office/parent company information
  - Template: `wordpress-setup/templates/supporting-pages/contact.html`
- [x] **Privacy Policy** - Updated with header/footer, date corrected to Oct 8, 2025
- [x] **Terms of Service** - Updated with header/footer, date corrected to Oct 8, 2025

#### Placeholder Pages (Oct 9, 2025)
- [x] **By Country** (/by-country/) - ✅ DEPLOYED (Page ID: 174)
  - Placeholder with header/footer for navigation
  - Custom blank template assigned
- [x] **Comparisons** (/comparisons/) - ✅ DEPLOYED (Page ID: 175)
  - Placeholder with header/footer for navigation
  - Custom blank template assigned
- [x] **Blog** (/blog/) - ✅ DEPLOYED (Page ID: 176)
  - Placeholder with header/footer for navigation
  - Custom blank template assigned
- [x] **Cookie Policy** (/cookie-policy/) - ✅ DEPLOYED (Page ID: 177)
  - Placeholder with header/footer for navigation
  - Custom blank template assigned

#### 404 Page
- [x] **404 Not Found** - ✅ TEMPLATE CREATED (Oct 9, 2025)
  - Template created: `wordpress-setup/templates/supporting-pages/404.html`
  - Includes header/footer, helpful links, popular pages
  - NOTE: Requires theme-level deployment (FTP/cPanel access needed)
  - WordPress REST API cannot override native 404 handler

### 💻 Technical Implementation

#### WordPress Setup (Day 4-5)
- [x] Upload logo files to WordPress media library
- [x] Upload favicon to WordPress and set as site icon
- [x] Custom blank template created and assigned to all pages
- [x] Template ID: `wp-custom-template-custom-template-blank`
- [x] Nuclear CSS strategy implemented to hide WordPress theme elements
- [x] Scripts created:
  - `create_blank_template.py` - Core wrapper with nuclear CSS
  - `update_all_pages_nuclear.py` - Batch page update utility (updated with all 10 pages)
  - `assign_blank_template_auto.py` - Template assignment automation
  - `update_headers_consistent.py` - Automated header injection across all pages
  - `update_footers_consistent.py` - Automated footer injection across all pages
- [x] **Site Structure Consistency Fixed** (Oct 8, 2025):
  - Fixed PTE and Duolingo pages (removed HTML DOCTYPE wrappers)
  - Added consistent header with logo and "Home" navigation to all pages
  - Verified footer consistency across all 7 pages
- [x] **Component-Based Header/Footer System** (Oct 9, 2025):
  - Created `templates/_components/header.html` - PRD-compliant navigation with dropdowns
  - Created `templates/_components/footer.html` - 4-column PRD structure
  - Header is sticky (sticky top-0 z-50) with backdrop blur
  - All pages updated via component injection scripts
  - 10 pages deployed with consistent header/footer
- [ ] Update site title and tagline
- [ ] Configure permalink structure (/page-name/ format)

#### Homepage Build
- [x] Homepage v1 built with basic structure
- [x] Custom header with logo and "Take Quiz" CTA button
- [x] Hero section with gradient background and brand colors
- [x] Test comparison cards (TOEFL, IELTS, PTE)
- [x] Custom footer with Privacy/Terms links
- [x] Full Tailwind CSS integration via CDN
- [x] Assigned custom blank template
- [ ] Build Section 1: Hero (redesign with new messaging)
  - Add H1 with gradient text styling
  - Add subhead paragraphs
  - Create prominent CTA button (links to quiz.testselector.com)
  - Add trust signals
  - Add reassurance text

- [ ] Build Section 2: Problem/Myths
  - 4 myth-busting cards with ❌ icons
  - Grid layout (2x2 on desktop, stack on mobile)
  - Truth statement box

- [ ] Build Section 3: How It Works
  - 3-step process with numbers
  - Visual icons for each step
  - Time commitment callout
  - Secondary CTA button

- [ ] Build Section 4: Differentiation
  - 4 feature cards with emoji icons
  - Benefit-focused descriptions

- [ ] Build Section 5: Social Proof
  - 3 testimonial cards
  - Attribution with test taken + score
  - Stats section (3 metrics)
  - Final CTA button

- [ ] Build Section 6: FAQ
  - Accordion-style Q&A
  - Implement FAQ schema markup
  - 5 questions with detailed answers

- [ ] Build Section 7: Final CTA
  - Centered CTA box
  - Large button
  - Final reassurance

#### CSS Styling
- [ ] Create custom CSS file or add to theme
- [ ] Implement mobile-first responsive design
- [ ] Style hero section (gradient text, prominent button)
- [ ] Style myth-busting cards
- [ ] Style testimonial cards
- [ ] Style FAQ accordion
- [ ] Test on mobile devices (iPhone, Android)
- [ ] Test on tablets (iPad)
- [ ] Test on desktop (Chrome, Firefox, Safari)

#### Test Guide Pages Build (Day 5-6)
- [ ] Create 4 WordPress pages with custom blank template
- [ ] Build consistent structure across all 4 pages
- [ ] Add CTAs linking to quiz
- [ ] Implement internal linking between guides
- [ ] Add breadcrumbs (Home > Test Guides > [Test])

### 🔍 SEO Implementation (Day 6)

#### Technical SEO
- [ ] Write unique meta titles for all pages (50-60 chars)
- [x] **Write unique meta descriptions for all pages (150-160 chars)** - ✅ COMPLETED (Oct 8, 2025):
  - Homepage: 155 chars
  - TOEFL Guide: 153 chars
  - IELTS Guide: 151 chars
  - PTE Guide: 152 chars
  - Duolingo Guide: 154 chars
  - Privacy Policy: 159 chars
  - Terms of Service: 157 chars
- [x] **IMPLEMENT meta descriptions via WordPress REST API** - ✅ COMPLETED (Oct 8, 2025):
  - Created `add_meta_descriptions.py` script
  - Successfully updated all 7 pages via WordPress REST API
  - Meta descriptions now visible in page excerpts
- [ ] Verify H1 tags (one per page, keyword-focused)
- [ ] Implement heading hierarchy (H1 > H2 > H3)
- [ ] Add alt text to all images
- [ ] Create XML sitemap (use Yoast or RankMath)
- [ ] Submit sitemap to Google Search Console
- [ ] Submit sitemap to Bing Webmaster Tools

#### Schema Markup
- [x] **Implement Organization schema on homepage** - ✅ COMPLETED (Oct 8, 2025)
- [x] **Implement FAQPage schema on homepage FAQ section** - ✅ COMPLETED (Oct 8, 2025)
- [x] **Implement Article schema on test guide pages** - ✅ COMPLETED (Oct 8, 2025):
  - TOEFL Guide: Article schema with datePublished, dateModified
  - IELTS Guide: Article schema with complete metadata
  - PTE Guide: Article schema with publisher info
  - Duolingo Guide: Article schema with complete structure
- [ ] Implement BreadcrumbList schema on all pages
- [ ] Test schema markup with Google Rich Results Test

#### Internal Linking
- [x] **Link homepage to all 4 test guides** - ✅ COMPLETED (Oct 8, 2025):
  - Homepage footer has all 4 test guide links
  - Test comparison section links to individual guides
- [x] **Cross-link between test guides** - ✅ COMPLETED (Oct 8, 2025):
  - Added "Related Test Guides" section to all 4 test guides
  - Each guide links to the other 3 guides
  - 3-card grid layout with emoji icons and descriptions
- [x] **Link test guides back to homepage** - ✅ COMPLETED (Oct 8, 2025):
  - All test guides have "Home" link in header navigation
  - Footer on all pages links back to homepage
- [ ] Create contextual links (3-5 per page)
- [ ] Vary anchor text naturally

### 📊 Analytics Setup (Day 6)
- [ ] Install Google Analytics 4
- [ ] Set up Google Search Console
- [ ] Configure conversion tracking (quiz start, quiz completion)
- [ ] Set up event tracking (button clicks, scroll depth)
- [ ] Create custom dashboard for key metrics
- [ ] Set up weekly automated reports

### 🧪 Testing & QA (Day 7)

#### Functional Testing
- [ ] Test all CTAs link correctly
- [ ] Test all internal links work
- [ ] Test mobile navigation
- [ ] Test quiz button opens correctly
- [ ] Test form submissions (if any)
- [ ] Test on 3+ browsers (Chrome, Firefox, Safari)
- [ ] Test on mobile devices (iOS, Android)

#### Performance Testing
- [ ] Run Google PageSpeed Insights
- [ ] Target: >90 mobile score
- [ ] Target: <3s load time
- [ ] Optimize images if needed (WebP format)
- [ ] Enable caching
- [ ] Enable compression

#### SEO Validation
- [ ] Verify all meta tags present
- [ ] Verify schema markup validates
- [ ] Check mobile-friendliness
- [ ] Verify canonical URLs
- [ ] Check for broken links
- [ ] Verify sitemap accessible

#### Cross-Browser Testing
- [ ] Chrome (desktop & mobile)
- [ ] Firefox (desktop)
- [ ] Safari (desktop & mobile)
- [ ] Edge (desktop)

### 🚀 Deployment (Day 7)

#### Pre-Launch Checklist
- [ ] Backup current WordPress site
- [ ] Set new homepage as site front page
- [ ] Update navigation menus
- [ ] Test all critical paths
- [ ] Clear all caches
- [ ] Final review of all content

#### Launch
- [ ] Deploy new homepage
- [ ] Deploy 4 test guide pages
- [ ] Update navigation to include "Test Guides"
- [ ] Monitor analytics for issues
- [ ] Monitor error logs
- [ ] Watch for any broken elements

#### Post-Launch Monitoring (First 48 hours)
- [ ] Monitor homepage traffic
- [ ] Monitor quiz start rate (target: 60%)
- [ ] Check bounce rate (target: <40%)
- [ ] Monitor Core Web Vitals
- [ ] Check for any console errors
- [ ] Monitor user feedback/contact form

---

## v0.7 QUIZ BACKEND REFACTOR (WEEK 2)

### Backend API Refactor
**Goal**: FastAPI must return JSON only (NO HTML)

- [ ] Refactor /api/v1/quiz/start endpoint (return JSON)
- [ ] Refactor /api/v1/quiz/question endpoint (return JSON with question data)
- [ ] Refactor /api/v1/quiz/capture-lead endpoint (validate and store)
- [ ] Refactor /api/v1/quiz/results endpoint (return JSON with recommendations)
- [ ] Remove all HTML template rendering from FastAPI
- [ ] Add CORS configuration for WordPress domain

### Frontend Quiz Component
- [ ] Build standalone JavaScript quiz component (quiz-app.js)
- [ ] Create Tailwind CSS styling (quiz.css)
- [ ] Implement AJAX calls to FastAPI backend
- [ ] Build lead capture modal
- [ ] Add email validation
- [ ] Add mobile number formatting
- [ ] Test end-to-end quiz flow

### Infrastructure
- [ ] Set up CloudFlare CDN for static assets
- [ ] Upload quiz-app.js to CDN
- [ ] Upload quiz.css to CDN
- [ ] Test script tag inclusion on WordPress
- [ ] Configure api.testselector.com DNS
- [ ] Configure cdn.testselector.com DNS

---

## v1.0 PRODUCTION MVP (WEEKS 3-4)

### Infrastructure & Database
- [ ] Install PostgreSQL on EC2
- [ ] Migrate from SQLite to PostgreSQL
- [ ] Install/configure Redis for sessions
- [ ] Set up automated database backup
- [ ] Configure environment variables
- [ ] Update FastAPI deployment

### Real Data Collection
- [ ] Collect TOEFL requirements for top 50 universities
- [ ] Collect IELTS requirements for top 50 universities
- [ ] Add immigration requirements (USA, UK, Canada, Australia)
- [ ] Add professional certification requirements
- [ ] Create data update scripts

### Three Use Case Implementation
- [ ] Study Abroad Flow (university selection, country, program level)
- [ ] Immigration Flow (visa type, point calculation, pathway)
- [ ] Professional Certification Flow (profession, licensing body)

### Basic Galvanize Integration
- [ ] Create hardcoded Galvanize course data
- [ ] Display courses in results
- [ ] Add tracking URLs
- [ ] Test course display

---

## DATA COLLECTION & ETL PIPELINE (FROM feature/improvements)

### Data Collection Infrastructure - ALL COMPLETED ✅

**TOEFL Scraper** (✅ COMPLETED)
- ✅ Production scraper: `stagehand-workflow/ets_scraper.py`
- ✅ Batch processing system: 16 batches, 15,147 records total
- ✅ Success rate: 97.4% (14,749 validated records)
- ✅ Output file: `outputs/toefl_institutions.csv`
- ✅ Failed records: `outputs/toefl_failed.csv` (398 dental schools)
- ✅ Merge script: `stagehand-workflow/merge_batches.py`
- ✅ Progress monitoring: `stagehand-workflow/check_progress.sh`
- ✅ Execution time: ~40 hours across all batches

**Duolingo English Test Scraper** (✅ COMPLETED)
- ✅ Production scraper: `quiz_application/scripts/duolingo_scrape_accepting_institutions.py`
- ✅ Pagination handling: 403 pages scraped
- ✅ Success rate: 100% (4,018 unique institutions)
- ✅ Output file: `outputs/duolingo_institutions.csv`
- ✅ Deduplication: By (name, location) tuple
- ✅ JSONL and CSV formats: `outputs/mappings/duolingo_orgs_raw.*`
- ✅ Execution time: 44.8 minutes for full scrape
- ✅ Features: Pilot mode, manual selector override, rate limiting

**IELTS Scraper** (✅ COMPLETED)
- ✅ Production scraper: `quiz_application/scripts/ielts_scrape_who_accepts.py`
- ✅ Pagination handling: 1,577 pages scraped (8 cards per page)
- ✅ Success rate: 100% (12,608 unique organizations)
- ✅ Output file: `outputs/ielts_institutions.csv`
- ✅ Organization classification: Education, Employer, Government
- ✅ Location parsing: city, state, country components
- ✅ JSONL and CSV formats: `outputs/mappings/ielts_orgs_raw.*`
- ✅ Retry logic: 3 attempts with 5-second backoff
- ✅ Rate limiting: 2-4 second delays

**PTE Academic Scraper** (✅ COMPLETED)
- ✅ 3,894 organizations collected
- ✅ Output file: `outputs/pte_institutions.csv`
- ✅ Global coverage: AUS, GBR, USA, CAN, FIN, NZL, etc.

**Total Raw Records**: 35,269 institutions from 4 test providers

### ETL Pipeline Implementation - ✅ MOSTLY COMPLETE (Oct 31, 2025)

**Stage 1: Extract** (✅ COMPLETED - October 2025)
- ✅ TOEFL dataset: 14,749 records
- ✅ IELTS dataset: 12,608 records
- ✅ Duolingo dataset: 4,018 records
- ✅ PTE dataset: 3,894 records
- **Total**: 35,269 raw institution records

**Stage 2: Transform** (✅ COMPLETED - Oct 31, 2025)
- ✅ Implement name normalization (lowercase, punctuation removal, whitespace cleanup)
- ✅ Location extraction (cities and countries from organization names)
- ✅ Pattern protection (preserve "University of [City]" institutional names)
- ✅ Fix critical bug: 176 over-stripped names corrected across all datasets
- ✅ **Merge all 4 datasets into single file**
- ✅ **Filter for educational institutions only** (removed employers, government agencies)
- ✅ **Cross-dataset deduplication completed**
- ✅ **OUTPUT**: `unique_universities.csv` - 20,485 educational institutions (1.7MB)
- ✅ **Test acceptance flags**: TOEFL, IELTS, PTE, Duolingo (TRUE/FALSE columns)
- ✅ **Location data**: country, city, state preserved
- **File ready for PostgreSQL import**

**Stage 3: PostgreSQL Database Setup** (⏳ PENDING - NEXT TASK)
- ⏳ Install PostgreSQL 15+ (EC2 or local)
- ⏳ Create database: `testselector_db`
- ⏳ Deploy schema: `quiz_application/database/schema_postgresql.sql` (18 tables)
- ⏳ Create database user and set permissions
- ⏳ Configure connection pooling

**Stage 4: Load - Organizations Table** (⏳ PENDING)
- ⏳ Write Python script to import `unique_universities.csv` (20,485 records)
- ⏳ Parse CSV and insert into `organizations` table
  - Map `org_name` → `canonical_name` and `display_name`
  - Create `normalized_name` (lowercase for matching)
  - Set `org_type` = 'education' (already filtered)
  - Map `country` → `country_code` (use country lookup)
  - Preserve `city`, `state` in location fields
- ⏳ Handle duplicate detection on (normalized_name, country_code, city)
- ⏳ Log import statistics (success/failure counts)

**Stage 5: Populate Bridge Table** (⏳ PENDING)
- ⏳ Create `org_test_acceptance` many-to-many relationships from CSV boolean flags
- ⏳ For each organization:
  - If TOEFL=TRUE: Insert (org_id, test_id_toefl, source_dataset='toefl')
  - If IELTS=TRUE: Insert (org_id, test_id_ielts, source_dataset='ielts')
  - If PTE=TRUE: Insert (org_id, test_id_pte, source_dataset='pte')
  - If Duolingo=TRUE: Insert (org_id, test_id_duolingo, source_dataset='duolingo')
- ⏳ **Estimated relationships**: ~45,000-50,000 (many orgs accept multiple tests)
- ⏳ Set `first_seen_at` = CURRENT_TIMESTAMP

**Stage 6: Test Metadata** (⏳ PENDING - Seeds already in schema)
- ⏳ Verify 4 major tests in `tests` table (TOEFL, IELTS, PTE, Duolingo)
- ⏳ Add `cost_by_country`, turnaround times, score ranges
- ⏳ Populate `test_criteria` table with suitability scores
- ⏳ Insert major countries into `countries` table (USA, GBR, CAN, AUS, etc.)

**Stage 7: FastAPI Backend Migration** (⏳ PENDING)
- ⏳ Update `requirements.txt`: Add `psycopg2-binary`, `sqlalchemy`
- ⏳ Create database connection module with connection pooling
- ⏳ Update `main.py` to use PostgreSQL instead of SQLite
- ⏳ Update `recommendation_engine.py` to query organizations and org_test_acceptance
- ⏳ Test all API endpoints with real data
- ⏳ Update EC2 deployment with PostgreSQL connection string

**Stage 8: Validation & Testing** (⏳ PENDING)
- ⏳ Run orphaned records check
- ⏳ Verify coverage per test (how many orgs per test)
- ⏳ Generate data quality reports
- ⏳ Test recommendation engine with sample queries
- ⏳ Document final statistics (20,485 orgs, ~45K relationships)

### Data Quality Achievements

**Data Collection (Completed October 2025):**
- **Coverage**: 35,269 institutions across 100+ countries
- **Success Rates**: IELTS 100%, Duolingo 100%, TOEFL 97.4%, PTE 100%
- **Data Freshness**: All scraped October 2025
- **Source Tracking**: JSONB fields preserve original data for audit trail

**Data Normalization (Completed October 10, 2025):**
- **Normalized Datasets**:
  - Duolingo: 4,018 records → 4,012 unique names (16 duplicates)
  - PTE: 3,892 records → 3,734 unique names (154 duplicates)
  - IELTS: 12,608 records → 11,192 unique names (1,413 duplicates)
- **Critical Bug Fixed**: "University of [City]" pattern preservation
  - 176 institutions corrected (4 Duolingo + 124 PTE + 48 IELTS)
  - Example fix: "University of Toronto" preserved (was "university of")
  - Pattern detection: `\b(university|college|institute|school|academy) of [city]`
- **Duplicate Analysis**: 1,413 IELTS duplicates are legitimate multi-location organizations
  - Top: "University" (198 locations), "IDP Education" (100 offices), "British Embassy" (70 countries)
- **Output Location**: Final output in `unique_universities.csv` (intermediate files removed after ETL completion)
- **Normalization Reports**: Preserved in `outputs/logs/*_normalization_report.txt`

---

## STRATEGY DOCUMENTS CREATED (✅ COMPLETE)

### Planning Documents
- ✅ **SEO_KEYWORD_STRATEGY.md** - Complete keyword research and SEO plan
- ✅ **HOMEPAGE_REDESIGN_PLAN.md** - Section-by-section homepage specifications
- ✅ **SITE_ARCHITECTURE.md** - Complete site structure with all page templates
- ✅ **LOGO_FAVICON_SPECS.md** - Logo design specifications and brand guidelines

### Key Insights from Research
- **Emotional Positioning**: Confidence builder vs fear amplifier (opposite of PrepScholar)
- **Core Message**: "Context matters more than test features"
- **Primary Keywords**: "which english test should i take", "toefl vs ielts", "english test for [country]"
- **Competitive Advantage**: Context-based matching, no test prep upsell, pure recommendation
- **User Pain Points**: Decision paralysis, myth-based confusion, information overload

### Strategic Decisions
- **Homepage Focus**: Address anxiety first, quiz second
- **Content Strategy**: Myth-busting, context-based guidance
- **Navigation**: Simple 5-item header, comprehensive footer
- **SEO Approach**: Pillar pages (test guides) + topic clusters (comparisons, countries)
- **Logo Concept**: Compass + checkmark (navigation to confidence)

---

## COMPLETED WORK (Earlier Versions)

### AWS Infrastructure ✅
- ✅ Launch EC2 t3a.nano instance (18.136.193.4)
- ✅ Deploy FastAPI application
- ✅ Configure Nginx reverse proxy
- ✅ CORS enabled

### WordPress Setup ✅
- ✅ Install WordPress on Hostinger
- ✅ Configure custom domain testselector.com
- ✅ Create custom blank template
- ✅ Implement nuclear CSS overrides
- ✅ Create initial homepage, privacy policy, terms of service

### Version Control ✅
- ✅ Create Bitbucket repository
- ✅ Initialize git
- ✅ Create feature/three-path-quiz-flow branch

### Project Cleanup ✅ (November 4, 2025)
- ✅ Removed backup files (4 .bak files from quiz_application/backend/)
- ✅ Removed system files (2 .DS_Store files)
- ✅ Removed empty directories (scripts/, downloads/)
- ✅ Removed data analysis visualizations (6 PNG files, data_analysis/ directory)
- ✅ Updated CLAUDE.md to reflect current directory structure
- ✅ Updated TASKS.md to reflect cleanup and current status
- **Result**: Reduced from 159 files to ~110 files, cleaner project structure

---

## Notes

- **Current Focus**: v0.6 Homepage Redesign (Week 1)
- **Key Deliverables This Week**:
  1. Logo and favicon
  2. Redesigned homepage with emotional positioning
  3. 4 test guide pages (TOEFL, IELTS, PTE, Duolingo)
  4. SEO foundation (meta tags, schema, internal linking)
  5. Analytics setup
- **Success Metrics**:
  - Quiz start rate: Target 60% of homepage visitors
  - Bounce rate: Target <40%
  - Page load time: <3 seconds
  - Mobile score: >90
- **Next Week**: Quiz backend refactor to JSON-only API

*Owner: Development Team*
*Last Review: 2025-11-04*
*Next Review: Daily during v0.6 execution*
