# CLAUDE.md - TestSelector.com Project Constraints

## Table of Contents

1. [Critical: Folder Structure Rules](#critical-folder-structure-rules)
   - Documentation Files (Root Level)
   - Project Folders (Clean Structure)

2. [Current Implementation Status (v0.6)](#-current-implementation-status-v06---october-2025)
   - WordPress Site Status
   - Data Collection Status (FROM feature/improvements)
   - Backend Quiz System Status
   - Next Phase: Homepage Redesign

3. [Project Identity](#project-identity)

4. [Technology Stack (Final Decision)](#technology-stack-final-decision)
   - Architecture: WordPress Frontend + FastAPI Backend
   - Integration Method
   - Why This Architecture

5. [Budget Constraints](#budget-constraints)
   - One-time Costs
   - Monthly Costs

6. [Development Timeline](#development-timeline)

7. [Key Business Metrics](#key-business-metrics-non-negotiable)

8. [Partner Integrations](#partner-integrations)
   - Confirmed Partners
   - Target Partners

9. [Quiz Specifications](#quiz-specifications-7-steps)

10. [Content Strategy](#content-strategy)
    - Initial Launch Content
    - Ongoing Content Production

11. [SEO Requirements](#seo-requirements)
    - Technical SEO
    - Target Rankings

12. [Unified Database Schema](#unified-database-schema-single-source-of-truth)
    - Schema Architecture
    - Key Design Decisions
    - When Building Features

13. [Data Collection Progress](#data-collection-progress-from-featureimprovements)
    - TOEFL DI Code Scraping (COMPLETED ✅)
    - Duolingo English Test Scraping (COMPLETED ✅)
    - IELTS Scraping (COMPLETED ✅)
    - PTE Academic Scraping (COMPLETED ✅)
    - Next Steps: ETL Pipeline

14. [Development Workflow Rules](#development-workflow-rules)

15. [Common Mistakes to Avoid](#common-mistakes-to-avoid)

16. [WordPress-Specific Lessons Learned](#wordpress-specific-lessons-learned)
    - Critical Issues Solved
    - WordPress REST API Patterns
    - Key WordPress Files

17. [Quality Standards](#quality-standards)
    - Code Quality
    - Performance Standards

18. [Security Requirements](#security-requirements)
    - WordPress Security
    - API Security

19. [AI Agent Usage Guidelines](#ai-agent-usage-guidelines)
    - When to Use Specialized Agents
    - Data Integrity Rules

20. [Communication Style](#communication-style)

21. [Success Criteria](#success-criteria)

---

## CRITICAL: Folder Structure Rules

### Documentation Files (Root Level)
**ONLY these 4 documentation files should exist at the root:**
1. `PRODUCT_REQUIREMENTS_DOCUMENT.md` - Complete business requirements
2. `TECHNICAL_IMPLEMENTATION.md` - Technical architecture and implementation details
3. `TASKS.md` - Granular task checklist with daily breakdowns
4. `CLAUDE.md` - This file (project constraints and guidance)

### Project Folders (Clean Structure - November 4, 2025)
```
test-selector/
│
├── quiz_application/         # 🎯 Complete quiz system (backend)
│   ├── backend/              # FastAPI application (quiz.testselector.com)
│   │   ├── main.py           # FastAPI app with quiz endpoints
│   │   ├── recommendation_engine.py  # Quiz logic and recommendations
│   │   ├── requirements.txt  # Python dependencies (FastAPI, Uvicorn, Pydantic)
│   │   └── database/         # Backend database directory
│   │       └── quiz.db       # SQLite database (backend copy)
│   ├── database/             # Database schemas and files
│   │   ├── __init__.py       # Database initialization
│   │   ├── quiz.db           # SQLite database (main copy)
│   │   ├── schema.sql        # SQLite schema
│   │   ├── schema_postgresql.sql  # PostgreSQL schema (732 lines, 18 tables)
│   │   └── seed_data.sql     # Seed data for development
│   ├── data/                 # Test requirements data
│   │   └── universities.json # University data
│   ├── tests/                # Test suite
│   │   ├── integration-test.html
│   │   ├── debug-checkbox.html
│   │   ├── test-checkbox-real.html
│   │   └── quiz-state-machine.test.js
│   ├── static/               # Static frontend files (legacy)
│   │   ├── index.html
│   │   ├── quiz-state-machine.js
│   │   └── university-search.js
│   ├── scripts/              # Deployment and utility scripts
│   │   ├── deploy_existing_app.sh
│   │   ├── deploy_to_ec2.sh
│   │   ├── import_universities.py
│   │   ├── import_universities_to_postgres.py
│   │   ├── setup_bitbucket.sh
│   │   ├── duolingo_scrape_accepting_institutions.py
│   │   └── ielts_scrape_who_accepts.py
│   ├── database.py           # PostgreSQL database manager
│   └── run-tests.sh          # Test runner
│
├── quiz-frontend/            # ✅ React quiz frontend (Vite + Tailwind)
│   ├── src/                  # React components and logic
│   │   ├── components/       # Quiz components (Dropdown, Results, etc.)
│   │   ├── hooks/            # React custom hooks
│   │   ├── utils/            # Utility functions (API client)
│   │   ├── App.jsx           # Main app component
│   │   ├── main.jsx          # React entry point
│   │   └── styles.css        # Custom styles
│   ├── .env.development      # Development environment config
│   ├── .env.production       # Production environment config
│   ├── index.html            # HTML entry point
│   ├── package.json          # Frontend dependencies
│   ├── package-lock.json     # Lock file
│   ├── vite.config.js        # Vite build configuration
│   ├── tailwind.config.js    # Tailwind CSS configuration
│   ├── postcss.config.js     # PostCSS configuration
│   ├── README.md             # Frontend documentation
│   ├── DEPLOYMENT_GUIDE.md   # Deployment instructions
│   └── WORDPRESS_INTEGRATION.md  # WordPress integration guide
│
├── wordpress-setup/          # ✅ WordPress site management
│   ├── templates/            # Organized page HTML templates
│   │   ├── homepage/         # Homepage templates
│   │   │   └── home.html     # Production homepage
│   │   ├── test-guides/      # Test guide pages
│   │   │   ├── toefl.html    # TOEFL Academic guide
│   │   │   ├── ielts.html    # IELTS Academic guide
│   │   │   ├── pte.html      # PTE Academic guide
│   │   │   └── duolingo.html # Duolingo English Test guide
│   │   ├── supporting-pages/ # Legal and info pages
│   │   │   ├── privacy.html  # Privacy Policy
│   │   │   ├── terms.html    # Terms of Service
│   │   │   ├── about.html    # About page
│   │   │   ├── contact.html  # Contact page
│   │   │   ├── how-it-works.html  # How It Works page
│   │   │   └── 404.html      # 404 error page
│   │   ├── _components/      # Shared header/footer components
│   │   │   ├── header.html   # Shared sticky header
│   │   │   └── footer.html   # Shared footer
│   │   ├── archive/          # Historical versions and deprecated files
│   │   └── quiz-page.html    # Quiz integration page template
│   ├── create_blank_template.py       # Core wrapper with nuclear CSS
│   ├── update_all_pages_nuclear.py    # Batch page update utility
│   ├── assign_blank_template_auto.py  # Template assignment via REST API
│   ├── add_meta_descriptions.py       # SEO meta description updater
│   ├── configure_yoast_seo.py         # Yoast SEO configuration
│   ├── deploy_quiz_page.py            # Quiz page deployment
│   ├── update_headers_consistent.py   # Header update utility
│   ├── update_footers_consistent.py   # Footer update utility
│   ├── upload_logo_favicon.py         # Logo/favicon uploader
│   ├── yoast_seo_manual_guide.md      # Yoast SEO setup guide
│   ├── .wp-credentials       # WordPress API credentials (gitignored)
│   └── README.md             # WordPress setup documentation
│
├── outputs/                  # Scraped data storage (FROM feature/improvements)
│   ├── toefl_institutions.csv  # 14,749 validated TOEFL records
│   ├── ielts_institutions.csv  # 12,608 IELTS records
│   ├── duolingo_institutions.csv  # 4,018 Duolingo records
│   ├── pte_institutions.csv  # 3,894 PTE records
│   ├── toefl_failed.csv      # 398 failed TOEFL lookups
│   ├── logs/                 # Scraper execution logs
│   │   ├── ets_scraper.log
│   │   ├── ielts_scrape.log
│   │   ├── duolingo_scrape.log
│   │   ├── *_normalization_report.txt
│   │   └── *_cleaning_report.txt
│   └── mappings/             # Raw scrape data
│       ├── duolingo_orgs_raw.csv
│       ├── duolingo_orgs_raw.jsonl
│       ├── ielts_orgs_raw.csv
│       └── ielts_orgs_raw.jsonl
│
├── stagehand-workflow/       # Web scraping automation (FROM feature/improvements)
│   ├── ets_scraper.py        # TOEFL DI code scraper (15,147 records)
│   └── retry_failed_toefl.py # TOEFL retry script
│
├── assets/                   # Branding and design assets
│   ├── Updated_Logo.jpg      # Official logo (1392x752px)
│   ├── Logo.jpg              # Original logo
│   ├── logo-header.png       # Header logo variants
│   ├── logo-header@2x.png    # Retina header logo
│   ├── logo-square.png       # Square logo
│   ├── logo-16-9.png         # 16:9 aspect ratio
│   ├── logo-4-3.png          # 4:3 aspect ratio
│   ├── logo-2-1.png          # 2:1 aspect ratio
│   ├── apple-touch-icon.png  # iOS icon
│   ├── favicon-*.png         # Favicon in multiple sizes (16-512px)
│   ├── favicon.ico           # ICO format favicon
│   ├── favicon.jpeg          # JPEG favicon
│   ├── site.webmanifest      # PWA manifest
│   ├── brand-colors.json     # Brand color palette
│   ├── generate_logo_variants.py     # Logo generator script
│   └── generate_logo_variants_v2.py  # Logo generator v2
│
├── database/                 # Database files
│   └── quiz.db               # SQLite database (root copy)
│
├── unique_universities.csv   # ✅ ETL OUTPUT - 20,485 deduplicated educational institutions
│                             # Ready for PostgreSQL import (1.7MB)
│
├── 2025 QS Subject Ranking.xlsx  # QS ranking data (2.1MB)
│
├── .gitignore                # Git ignore rules
├── .claude/                  # Claude Code configuration
│   └── settings.local.json
├── CLAUDE.md                 # This file - Project context and constraints
├── PRODUCT_REQUIREMENTS_DOCUMENT.md  # Business requirements
├── TASKS.md                  # Task checklist and progress
├── TECHNICAL_IMPLEMENTATION.md       # Technical architecture
├── MERGE_STRATEGY.md         # Branch merge documentation (October 2025)
├── package.json              # Node.js dependencies for scrapers
└── venv/                     # Python virtual environment (gitignored)
```

**Core Project Structure:**
1. **quiz_application/** - FastAPI backend with database and quiz logic
2. **quiz-frontend/** - React frontend (Vite + Tailwind) with environment configs
3. **wordpress-setup/** - WordPress page templates and deployment scripts

**Data Collection & ETL (FROM feature/improvements):**
4. **outputs/** - Raw scraped data (35,269 records from 4 test providers)
5. **stagehand-workflow/** - Playwright-based web scraping scripts
6. **unique_universities.csv** - ✅ Merged, filtered, deduplicated data (20,485 educational institutions)

**Assets & Configuration:**
7. **assets/** - Logo, branding, favicons (24 files total)
8. **database/** - SQLite database (temporary, 3 copies exist - consolidation needed)

**Recently Removed (November 4, 2025):**
- ~~`data_analysis/`~~ - PNG visualizations removed (no longer needed)
- ~~`scripts/`~~ - Empty directory removed
- ~~`downloads/`~~ - Empty directory removed
- ~~`.bak` files~~ - Backup files removed (4 files)

**CRITICAL RULES:**
- **DO NOT delete any existing folders** - They contain working code
- **DO NOT create additional documentation** - Use only the 4 root files (+ MERGE_STRATEGY.md)
- **DO NOT reorganize existing code** - Preserve current structure

## 🎯 Current Implementation Status (v0.6 - October 2025)

### ✅ COMPLETED: WordPress Site Foundation (testselector.com)
**Live Site**: https://testselector.com
**Status**: Production-ready content pages

**Implemented Pages:**
1. **Homepage** (Page ID: 47) - https://testselector.com
   - 7-section emotional positioning layout
   - Nunito font, modern gradient buttons, strong section contrast
   - Myth-busting cards with 2x2 grid layout
   - Honest messaging about email collection and partner courses
   - Template: `wordpress-setup/templates/homepage/home.html`

2. **Test Guide Pages** (All deployed with complete 9-section structure):
   - **TOEFL Guide** (Page ID: 136) - https://testselector.com/toefl-guide/
   - **IELTS Guide** (Page ID: 137) - https://testselector.com/ielts-guide/
   - **PTE Guide** (Page ID: 138) - https://testselector.com/pte-guide/
   - **Duolingo Guide** (Page ID: 140) - https://testselector.com/duolingo-guide/
   - Templates: `wordpress-setup/templates/test-guides/`

3. **Supporting Pages**:
   - **How It Works** (Page ID: 168) - https://testselector.com/how-it-works/
   - **About** (Page ID: 170) - https://testselector.com/about/
   - **Contact** (Page ID: 172) - https://testselector.com/contact/
   - Privacy Policy (Page ID: 49)
   - Terms of Service (Page ID: 50)
   - Templates: `wordpress-setup/templates/supporting-pages/`

4. **Placeholder Pages** (for SEO structure):
   - **By Country** (Page ID: 174) - https://testselector.com/by-country/
   - **Comparisons** (Page ID: 175) - https://testselector.com/comparisons/
   - **Blog** (Page ID: 176) - https://testselector.com/blog/
   - **Cookie Policy** (Page ID: 177) - https://testselector.com/cookie-policy/
   - All with header/footer for consistent navigation

5. **404 Page Template**:
   - Template created: `wordpress-setup/templates/supporting-pages/404.html`
   - Ready for theme-level deployment (requires FTP access)
   - WordPress REST API limitation prevents automatic deployment

**Test Guide Structure** (9 sections each):
- Header with hero messaging
- Quick Facts (duration, cost, validity, format)
- Test Format Breakdown (section-by-section details)
- Scoring System (scale, requirements, conversions)
- Where It's Accepted (countries, institutions, immigration)
- Pros & Cons (5 each with detailed explanations)
- Who Should Take This Test (6 student profiles)
- FAQs (5 test-specific questions with collapsible answers)
- Final CTA (link to quiz with email collection notice)

**Design System**:
- Nunito font from Google Fonts
- Brand colors: Navy (#222f40), Blue (#3498db), Green (#27ae60)
- Modern gradient buttons with hover effects
- Responsive Tailwind CSS with md: breakpoints
- Consistent card patterns across all pages

**Strategic Positioning**:
- Confidence builder approach vs competitor fear tactics
- Context-driven recommendations over feature comparisons
- Honest about email collection and partner course recommendations
- Anxiety-reducing messaging throughout

**Technical Implementation:**
- **WordPress Theme**: Twenty Twenty-Five (default)
- **Custom Template**: `wp-custom-template-custom-template-blank` (created via WordPress admin)
- **Nuclear CSS Strategy**: Aggressive CSS overrides to completely hide WordPress theme elements
- **Gutenberg HTML Blocks**: All content wrapped in `<!-- wp:html -->` blocks to prevent wpautop corruption
- **Tailwind CSS**: Loaded via CDN (https://cdn.tailwindcss.com)
- **Custom Header/Footer**: Component-based system in `templates/_components/`

**WordPress REST API Integration:**
- Authentication: HTTP Basic Auth with WordPress application password
- Page updates: `POST /wp-json/wp/v2/pages/{id}` with content and template
- Template assignment: Separate API call to assign custom blank template
- Settings updates: `POST /wp-json/wp/v2/settings` for homepage configuration

**Scripts for WordPress Management:**
- `wordpress-setup/create_blank_template.py` - Core wrapper function with nuclear CSS
- `wordpress-setup/update_all_pages_nuclear.py` - Batch page update utility
- `wordpress-setup/assign_blank_template_auto.py` - Template assignment automation

### ✅ COMPLETED: Data Collection (FROM feature/improvements)
**Status**: 35,269 institutions collected (97-100% success rates)

#### TOEFL DI Code Scraping (COMPLETED ✅)
**Status**: All 15,147 records processed with 97.4% success rate

**Implementation Details**:
- **Technology**: Playwright-based web scraper with JavaScript rendering support
- **Batch Processing**: 16 parallel batches (1,000 records each, batch 16 with 147 records)
- **Execution Time**: ~40 hours total across batches 1-16
- **Success Rate**: 14,749 successful / 15,147 total (97.4%)
- **Failed Records**: 398 (primarily F-series ADEA-PASS dental programs not in ETS database)

**Output Files** (outputs/ directory):
1. **toefl_institutions.csv** (1.4M)
   - 14,749 validated TOEFL-accepting institutions
   - Columns: DI Code, Organization Name, Org Type, Country, Official Name from ETS
   - Confirmed matches between Galvanize data and ETS database

2. **toefl_failed.csv** (26K)
   - 398 records where DI code lookup failed
   - Most are dental schools (F-codes) not in ETS TOEFL database
   - Useful for data quality analysis

**Key Scripts** (stagehand-workflow/):
1. **ets_scraper.py** - Main scraper with retry logic and rate limiting
2. **retry_failed_toefl.py** - Retry failed TOEFL lookups

**Note**: Batch merging and progress monitoring scripts were used during scraping but removed after completion.

#### Duolingo English Test Scraping (COMPLETED ✅)
**Status**: All 403 pages scraped with 100% success rate

**Implementation Details**:
- **Technology**: Playwright-based pagination scraper
- **Pagination Handling**: 403 pages (10 institutions per page)
- **Execution Time**: 44.8 minutes for full scrape
- **Success Rate**: 100% (all pages successfully scraped, 4,018 unique institutions)
- **Scraping Strategy**: Pagination via right arrow button clicks (SVG path detection)

**Output Files** (outputs/ directory):
1. **duolingo_institutions.csv**
   - 4,018 unique institutions (deduplicated by name + location)
   - Columns: organisation_name, location_text, first_seen_at, crawl_run_id
   - Global coverage across 100+ countries

2. **mappings/duolingo_orgs_raw.jsonl** and **mappings/duolingo_orgs_raw.csv**
   - Raw scrape data with page tracking
   - Preserves all metadata for audit trail

**Key Scripts** (quiz_application/scripts/):
1. **duolingo_scrape_accepting_institutions.py** - Main pagination scraper

**Key Features**:
- Obfuscated CSS class handling (div._2uvgE, h3._2PQ62, p.MXncZ)
- Manual selector override capability via --selectors flag
- Pilot mode for testing (--pilot flag for first 10 pages)
- Rate limiting (2-4 second delays between page clicks)

#### IELTS Scraping (COMPLETED ✅)
**Status**: All 1,577 pages scraped with 100% success rate

**Implementation Details**:
- **Technology**: Playwright-based pagination scraper
- **Pagination Handling**: 1,577 pages (8 organization cards per page)
- **Success Rate**: 100% (all pages successfully scraped, 12,608 unique organizations)
- **Scraping Strategy**: Page parameter-based pagination with retry logic

**Output Files** (outputs/ directory):
1. **ielts_institutions.csv**
   - 12,608 unique organizations (deduplicated by name + type + location)
   - Columns: organisation_name, organisation_type, location_text, first_seen_at, crawl_run_id
   - Organization Types: Education, Employer, Government
   - Global coverage across 100+ countries

2. **mappings/ielts_orgs_raw.jsonl** and **mappings/ielts_orgs_raw.csv**
   - Raw scrape data with page tracking
   - Location components parsed (city, state, country)

**Key Scripts** (quiz_application/scripts/):
1. **ielts_scrape_who_accepts.py** - Main production scraper

**Key Features**:
- Organization type classification (Education, Employer, Government)
- Location parsing (city, state, country)
- Retry logic (3 attempts per page with 5-second backoff)
- CSS selectors: `.organisation-card`, `.organisation-card__title`, `.organisation-card__organisation-type`
- Rate limiting (2-4 second delays)

#### PTE Academic Scraping (COMPLETED ✅)
**Status**: 3,894 institutions collected

**Output Files** (outputs/ directory):
1. **pte_institutions.csv**
   - 3,894 unique organizations
   - Columns: name, type, location
   - Global coverage (AUS, GBR, USA, CAN, FIN, NZL, etc.)

#### Data Normalization (COMPLETED ✅)
**Status**: All 3 datasets normalized with quality fixes (October 10, 2025)

**Critical Bug Fixed:**
- **Issue**: "University of [City]" patterns were being over-stripped
- **Example**: "University of Toronto" → "university of" ❌
- **Impact**: 176 institutions incorrectly normalized across all datasets
- **Fix**: Added pattern detection to preserve institutional names
- **Result**: All 176 records corrected, ready for ETL pipeline

**Normalized Datasets:**
1. **Duolingo**: 4,018 records → 4,012 unique normalized names (16 duplicates)
2. **PTE**: 3,892 records → 3,734 unique normalized names (154 duplicates)
3. **IELTS**: 12,608 records → 11,192 unique normalized names (1,413 duplicates)

**Output Files:**
- Normalization scripts and intermediate CSV files were used during ETL process
- Files removed after merging into `unique_universities.csv`
- Normalization reports preserved in `outputs/logs/*_normalization_report.txt`

**Duplicate Analysis:**
- **IELTS**: 1,413 duplicates = legitimate multi-location organizations
  - Top: "University" (198 locations), "IDP Education" (100 offices), "British Embassy" (70 countries)
  - Categories: Multi-campus universities, government agencies, education franchises
- **PTE**: 154 duplicates reduced from 289 (improved accuracy after fix)
- **Duolingo**: 16 duplicates (new matches found after preserving city names)

#### ETL Pipeline: MOSTLY COMPLETE ✅ (October 31, 2025)

**COMPLETED:**
- ✅ Merged all 4 datasets (TOEFL 14,749 + IELTS 12,608 + Duolingo 4,018 + PTE 3,894 = **35,269 total records**)
- ✅ Filtered for educational institutions only (removed employers, government agencies, etc.)
- ✅ Cross-dataset deduplication completed
- ✅ **Final Result: `unique_universities.csv` with 20,485 educational institutions**
- ✅ Test acceptance flags added (TOEFL, IELTS, PTE, Duolingo as TRUE/FALSE columns)
- ✅ Location data preserved (country, city, state)

**File Details:**
- **Location**: `/Users/mmkh/Documents/Galvanize_Projects/test-selector/unique_universities.csv`
- **Size**: 1.7MB
- **Records**: 20,485 unique educational institutions
- **Columns**: org_name, org_type, country, TOEFL, IELTS, PTE, Duolingo, city, state, pin
- **Status**: Ready for PostgreSQL import

**REMAINING TASKS:**
1. Install PostgreSQL (EC2 or local)
2. Create database and deploy schema (`quiz_application/database/schema_postgresql.sql`)
3. Write data loading script to import unique_universities.csv into:
   - `organizations` table (20,485 records)
   - `org_test_acceptance` table (many-to-many relationships for test acceptance)
4. Update FastAPI backend from SQLite to PostgreSQL
5. Test recommendation engine with real data

### 🚧 ACTIVE: v0.6 SEO Implementation (Week 1, Days 5-7)
**Meta Descriptions for All Pages** (150-160 characters, keyword-optimized):

1. **Homepage** (testselector.com):
   `"Find your perfect English test in 3 minutes. Get personalized TOEFL, IELTS, PTE or Duolingo recommendations based on your study destination, timeline and goals."`

2. **TOEFL Guide** (/toefl-guide/):
   `"Complete TOEFL iBT guide 2025: test format, scoring, acceptance, prep tips. Learn if TOEFL is right for your study abroad goals in USA, Canada, UK."`

3. **IELTS Guide** (/ielts-guide/):
   `"Complete IELTS Academic guide 2025: test format, band scores, acceptance, preparation. Perfect for UK, Australia, Canada university applications."`

4. **PTE Guide** (/pte-guide/):
   `"Complete PTE Academic guide 2025: AI scoring, 48-hour results, test format. Fast, fair English test for Australia, UK and New Zealand universities."`

5. **Duolingo English Test Guide** (/duolingo-guide/):
   `"Complete Duolingo English Test guide 2025: $59 at-home test, 1-hour duration, 48-hour results. Affordable English proficiency for study abroad."`

6. **Privacy Policy** (/privacy-policy/):
   `"TestSelector.com Privacy Policy: How we collect, use and protect your data. GDPR-compliant privacy practices for our English test recommendation quiz."`

7. **Terms of Service** (/terms-of-service/):
   `"TestSelector.com Terms of Service: User responsibilities, disclaimers and legal information for our free English test recommendation service."`

**Remaining SEO Tasks**:
- Schema.org JSON-LD markup (Article, FAQPage, Course schemas)
- Internal linking strategy between test guides
- Target keyword optimization
- Google Analytics 4 installation
- Google Search Console verification
- XML sitemap submission

**Reference**: See TASKS.md lines 276-301 for detailed SEO checklist

### 📋 NEXT: v0.7 Quiz Backend Refactor
**Goal**: FastAPI JSON-only API, no HTML rendering
**Timeline**: Week 2
**Status**: Not started
**Backend URL**: http://quiz.testselector.com (EC2: 18.136.193.4)
**Backend Location**: `quiz_application/backend/`
**Current State**: Basic quiz flow working with SQLite
**Planned Changes**:
- Integrate multi-persona flows (student/immigration/professional) from feature/improvements
- Migrate from SQLite to PostgreSQL with unified schema
- Refactor endpoints to return JSON only (remove HTML rendering)
- Add Redis for session management
- Build standalone JavaScript quiz component for WordPress integration
- Populate database with 35,269 institution records from outputs/

## Project Identity

- **Product Name**: TestSelector.com (NOT GlobalTestHub or any other name)
- **Domain**: testselector.com (✅ PURCHASED and configured)
- **Purpose**: English Language Test recommendation quiz for lead generation and SEO

## Technology Stack (FINAL DECISION)

### Architecture: WordPress Frontend + FastAPI Backend (AJAX-based)
**Critical Change**: NO iframe embedding. Clean separation of concerns.

**Frontend Layer (WordPress + Custom JavaScript)**:
- WordPress pages for SEO content and landing pages
- Standalone JavaScript quiz component (vanilla JS or React)
- Tailwind CSS for styling
- Direct AJAX calls to FastAPI backend
- Renders quiz UI inline on WordPress pages

**Backend Layer (FastAPI - JSON API only)**:
- Pure JSON API endpoints (no HTML rendering)
- Quiz logic and session management
- Recommendation algorithm
- Lead capture and validation
- Partner course matching
- PostgreSQL + Redis for data/sessions

**Integration Method**:
```html
<!-- WordPress page content -->
<div id="testselector-quiz-container"></div>
<script src="https://cdn.testselector.com/quiz-app.js"></script>
```

**Why This Architecture**:
- ✅ No iframe = seamless UX
- ✅ Full styling control with Tailwind
- ✅ WordPress handles SEO/content
- ✅ FastAPI handles complex logic
- ✅ Single domain experience
- ✅ Mobile-optimized
- ✅ 4-week timeline maintained

### Infrastructure
- **WordPress Hosting**: Hostinger (existing account) - $15/month
- **FastAPI Hosting**: AWS EC2 t3a.nano (18.136.193.4) - $5/month
- **Static Assets CDN**: CloudFlare (free tier) for quiz-app.js and CSS
- **Database**: PostgreSQL (will migrate from SQLite) + Redis 7
- **Email**: SendGrid or Mailgun

## Budget Constraints

### One-time Costs ($315)
- ACF Pro: $49
- RankMath Pro: $59
- WP Rocket: $49
- Fluent Forms: $59
- Bricks Builder: Already owned
- WPML: $99

### Monthly Costs (~$65)
- Hostinger: $15/month (existing)
- Railway/Render: $20-50/month
- CloudFlare: Free tier initially

## Development Timeline

**STRICT 4-WEEK LAUNCH SCHEDULE:**
- Week 1: Infrastructure setup and backend deployment
- Week 2: WordPress development and quiz integration
- Week 3: Content creation and SEO optimization
- Week 4: Partner integration, testing, and launch

## Key Business Metrics (Non-negotiable)

- **Lead Target**: 10,000+ qualified leads/month
- **Traffic Target**: 500,000+ organic visitors/month
- **Lead Capture Rate**: 60% of quiz completions
- **Partner Conversion**: 5% click-through to partners
- **Revenue Goal**: $10,000+/month by month 6

## Partner Integrations

### Confirmed Partners
1. **Galvanize Test Prep** - TOEFL & IELTS courses (20-30% commission)
2. **ETS** - TOEFL registration with discount codes

### Future Partners
- PTE preparation providers
- Duolingo English Test prep
- University consulting services

## Quiz Specifications (7 Steps)

1. Study destination country selection
2. Study level (undergraduate/graduate/PhD)
3. Application timeline (0-3, 3-6, 6-12, 12+ months)
4. Test familiarity and preferences
5. Technical requirements (computer/paper)
6. Budget considerations
7. Institutional requirements

## Content Strategy

### Initial Launch Content (20 articles minimum)
- 5 Test Guides (TOEFL, IELTS, PTE, Duolingo, Cambridge)
- 5 Comparison Articles (TOEFL vs IELTS, etc.)
- 5 Country Guides (USA, UK, Canada, Australia, Europe)
- 5 Supporting Pages (About, Contact, Privacy, Terms, Cookie Policy)

### Ongoing Content Production
- 20 new articles/month
- 5 article updates/month
- 2 lead magnets/month
- 5 infographics/month

## SEO Requirements

### Technical SEO
- Page speed: <3 seconds globally
- Core Web Vitals: Green across all metrics
- Mobile responsiveness: 100%
- Schema markup: All content types
- XML sitemap: Automated

### Target Rankings
- "which english test should i take" - Top 3
- "toefl vs ielts" - Top 5
- "english test for study abroad" - Top 5
- Country-specific queries - Top 10

## Unified Database Schema (Single Source of Truth)

### Schema Architecture
TestSelector.com uses a **normalized PostgreSQL database** with many-to-many relationships to support the recommendation engine. The core design merges institution data from 4 test providers (TOEFL, IELTS, PTE, Duolingo) into a canonical `organizations` table, linked to tests via the `org_test_acceptance` bridge table.

**8 Core Tables**:
1. **organizations** - Canonical institution database (merged from 4 sources)
2. **tests** - Test metadata (TOEFL, IELTS, PTE, Duolingo)
3. **org_test_acceptance** - Many-to-many bridge table (organizations ↔ tests)
4. **test_criteria** - Qualitative test properties (difficulty, speaking mode)
5. **visa_rules** - Immigration eligibility by country and visa type
6. **user_profiles** - Quiz data capture linked to leads
7. **recommendations** - Ranked test results with rationale
8. **integration_partners** - Partner courses and commission structures

**Key Design Decisions**:
- PostgreSQL 15+ for JSONB support and ACID compliance
- Many-to-many via `org_test_acceptance` (prevents duplication)
- JSONB fields for flexible metadata (cost_by_country, preferences)
- Separate `test_criteria` table for ML scoring features
- ETL pipeline merges 4 datasets using fuzzy matching (Levenshtein distance)

**When building features**:
- Always query `org_test_acceptance` to find which tests an organization accepts
- Use `user_profiles` table to capture quiz responses (links to `leads`)
- Store recommendation results in `recommendations` table with full rationale
- Reference `visa_rules` table for immigration-specific recommendations

## Data Collection Progress (FROM feature/improvements)

**Summary**: All 4 test providers scraped successfully
- **TOEFL**: 14,749 records (97.4% success rate)
- **IELTS**: 12,608 records (100% success rate)
- **Duolingo**: 4,018 records (100% success rate)
- **PTE**: 3,894 records
- **TOTAL**: 35,269 raw records collected
- **Expected unique after ETL**: ~25,000-28,000 organizations

**Data Files Location**: `outputs/` directory
**Scraper Scripts Location**: `stagehand-workflow/` and `quiz_application/scripts/`

**Next Steps**:
1. ETL pipeline to deduplicate and merge all 4 datasets
2. Fuzzy matching algorithm (Levenshtein distance) for cross-dataset matching
3. Populate unified PostgreSQL database with canonical organization data
4. Link organizations to tests via `org_test_acceptance` bridge table

## Development Workflow Rules

1. **Check TASKS.md first** - Always review current progress
2. **Update TASKS.md immediately** - Mark tasks complete as you work
3. **No new documentation** - Update existing 4 files only
4. **Preserve existing code** - FastAPI code in `/elt-selector/` is reference
5. **Test everything** - Each component must be tested before marking complete
6. **Data collection** - Use stagehand-workflow/ for scraping tasks

## Common Mistakes to Avoid

1. **DO NOT** create additional documentation files
2. **DO NOT** use "GlobalTestHub" - the product is "TestSelector.com"
3. **DO NOT** propose Next.js - decision is WordPress + JavaScript/AJAX
4. **DO NOT** exceed the 4-week timeline
5. **DO NOT** use iframe embedding - use direct script tag inclusion
6. **DO NOT** render HTML from FastAPI - return JSON only

## WordPress-Specific Lessons Learned

### Critical Issues Solved

**1. WordPress wpautop Filter Corruption**
- **Problem**: WordPress wpautop filter automatically wraps HTML in `<p>` tags and adds `<br>` tags, breaking clean HTML structure
- **Solution**: Wrap ALL content in Gutenberg HTML blocks: `<!-- wp:html -->content<!-- /wp:html -->`
- **Impact**: Without this, custom HTML gets mangled with paragraph tags

**2. Theme Element Interference**
- **Problem**: WordPress themes (Twenty Twenty-Five) inject headers, footers, navigation, and page titles
- **Solution**: Nuclear CSS strategy with aggressive `!important` overrides to hide ALL theme elements
- **Key Classes to Hide**: `.site-header`, `header:not(.testselector-header)`, `.entry-title`, `.wp-block-post-title`

**3. Custom Template Creation**
- **Problem**: Cannot upload PHP files via REST API
- **Solution**: Create custom template via WordPress admin Theme Editor, assign via REST API
- **Template ID**: `wp-custom-template-custom-template-blank` (WordPress prepends `wp-custom-template-`)
- **Template Content**: Single line `<!-- wp:post-content /-->` to render page content

**4. Full-Width Layout Enforcement**
- **Problem**: WordPress themes constrain content width with containers
- **Solution**: CSS overrides forcing `max-width: 100% !important` and `width: 100% !important` on all containers
- **Target Elements**: `.site-content`, `#content`, `.content-area`, `main`, `article`, `.entry-content`

### WordPress REST API Patterns

**Authentication:**
```python
from requests.auth import HTTPBasicAuth
auth = HTTPBasicAuth("username", "application_password")
```

**Update Page Content:**
```python
response = requests.post(
    f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
    json={
        "title": "Page Title",
        "content": "<!-- wp:html -->\n{html_content}\n<!-- /wp:html -->",
        "status": "publish"
    },
    auth=auth
)
```

**Assign Custom Template:**
```python
response = requests.post(
    f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
    json={"template": "wp-custom-template-custom-template-blank"},
    auth=auth
)
```

**Set Homepage:**
```python
response = requests.post(
    f"{WP_URL}/wp-json/wp/v2/settings",
    json={
        "show_on_front": "page",
        "page_on_front": 47  # Homepage page ID
    },
    auth=auth
)
```

### Key WordPress Files

**Always Preserve:**
- `wordpress-setup/.wp-credentials` - WordPress API credentials (gitignored)
- `wordpress-setup/templates/homepage/home.html` - Production homepage
- `wordpress-setup/templates/test-guides/*.html` - 4 test guide pages
- `wordpress-setup/templates/supporting-pages/*.html` - Privacy/Terms pages
- `wordpress-setup/templates/_components/header.html` - Shared header
- `wordpress-setup/templates/_components/footer.html` - Shared footer
- `wordpress-setup/templates/archive/` - Historical versions (reference only)
- `wordpress-setup/create_blank_template.py` - Core wrapper function
- `wordpress-setup/update_all_pages_nuclear.py` - Batch update utility
- `wordpress-setup/assign_blank_template_auto.py` - Template assignment script

## Quality Standards

### Code Quality
- Follow WordPress coding standards for PHP
- Use FastAPI best practices for Python
- Implement proper error handling
- Add logging for debugging
- Comment complex logic only

### Performance Standards
- Quiz completion: <5 minutes average
- API response time: <500ms
- Page load: <3 seconds
- Database queries: Optimized with indexes
- Caching: Implement at all levels

## Security Requirements

### WordPress Security
- Wordfence Security plugin
- Regular updates
- Strong passwords
- File permissions hardening
- Database prefix change

### API Security
- Rate limiting (100 requests/minute)
- CORS properly configured
- Input validation
- SQL injection prevention
- API key authentication for partner endpoints

## AI Agent Usage Guidelines

### When to Use Specialized Agents
**Use agents for complex tasks requiring expertise:**
- `product-requirements-generator` - Creating comprehensive PRDs
- `systems-architect` - Technical architecture design
- `market-research-analyst` - Market data and competitive analysis
- `financial-analyst-fs` - ROI projections and business models
- `ui-ux-analyst` - User experience and interface design

**Agent Commands:**
- Always use the Task tool to launch agents
- Provide clear, specific prompts
- Review agent output critically
- Don't hallucinate - if data is unknown, mark as placeholder

### Data Integrity Rules
**When information is unknown:**
- Mark as `[PLACEHOLDER]` or `[TO BE RESEARCHED]`
- Include in data collection checklist
- Don't make up statistics or percentages
- Use ranges when estimates are needed (e.g., "20-40%")

## Communication Style

When working on this project:
- Be concise and direct
- Focus on implementation, not planning
- Update TASKS.md frequently
- Ask for clarification if needed
- Report blockers immediately
- Use agents for research and complex tasks
- Don't hallucinate data - use placeholders

## Success Criteria

The project is successful when:
1. Quiz captures 10,000+ leads/month
2. Site receives 500,000+ organic visitors/month
3. Partner commission exceeds $10,000/month
4. Launch completed within 4 weeks
5. All technical requirements met

---

**Remember**: This project has been thoroughly planned. Your role is to EXECUTE the plan documented in these four files, not to create new documentation or propose alternative architectures. Focus on implementation and delivery within the 4-week timeline.
