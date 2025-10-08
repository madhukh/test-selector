# CLAUDE.md - TestSelector.com Project Constraints

## CRITICAL: Folder Structure Rules

### Documentation Files (Root Level)
**ONLY these 4 documentation files should exist at the root:**
1. `PRODUCT_REQUIREMENTS_DOCUMENT.md` - Complete business requirements
2. `TECHNICAL_IMPLEMENTATION.md` - Technical architecture and implementation details
3. `TASKS.md` - Granular task checklist with daily breakdowns
4. `CLAUDE.md` - This file (project constraints and guidance)

### Project Folders (Preserve Existing Structure)
```
test-selector/
├── main.py                    # EXISTING - FastAPI application entry point
├── recommendation_engine.py   # EXISTING - Core recommendation logic
├── requirements.txt          # EXISTING - Python dependencies
├── database/                 # EXISTING - Database schema and init files
├── static/                   # EXISTING - Frontend assets (HTML, JS)
├── data/                     # EXISTING - Universities and test data
├── tests/                    # EXISTING - Test suite (JS and HTML tests)
├── scripts/                  # EXISTING - Deployment utilities
├── wordpress-plugin/         # EXISTING - WordPress integration files
├── stagehand-workflow/       # NEW - Web scraping automation
│   ├── ets_scraper.py       # COMPLETED - TOEFL DI code scraper (15,147 records)
│   ├── merge_batches.py     # COMPLETED - Batch file merger
│   ├── ielts_analyzer.py    # NEW - IELTS page structure analyzer
│   └── check_progress.sh    # NEW - Real-time batch progress monitor
└── outputs/                  # NEW - Scraped data storage
    ├── toefl_di_programs_fy26_successful.csv  # 14,749 validated records
    ├── toefl_di_programs_fy26_failed.csv      # 398 failed records
    └── logs/                 # Scraper execution logs
```

**CRITICAL RULES:**
- **DO NOT delete any existing folders** - They contain working code
- **DO NOT create additional documentation** - Use only the 4 root files
- **DO NOT reorganize existing code** - Preserve current structure

## Project Identity

- **Product Name**: TestSelector.com (NOT GlobalTestHub or any other name)
- **Domain**: testselector.com (to be purchased from Namecheap/GoDaddy)
- **Purpose**: English Language Test recommendation quiz for lead generation and SEO

## Technology Stack (FINAL DECISION)

### Frontend: WordPress + Bricks Builder
**Rationale**:
- Team has existing expertise with WordPress/Bricks
- Hostinger hosting already available
- 4-week timeline achievable (vs 8 weeks for Next.js)
- Proven SEO capabilities
- Lower development risk

### Backend: FastAPI (Python)
**Existing Code Location**: Root directory
- `main.py` - Quiz logic implementation and FastAPI app
- `recommendation_engine.py` - Recommendation algorithm
- `requirements.txt` - Python dependencies
- `database/` - Database management and schema files

### Infrastructure
- **WordPress Hosting**: Hostinger (existing account)
- **FastAPI Hosting**: Railway or Render ($20-50/month)
- **Database**: PostgreSQL 15 + Redis 7
- **CDN**: CloudFlare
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

## Data Collection Progress

### TOEFL DI Code Scraping (COMPLETED ✅)
**Status**: All 15,147 records processed with 97.4% success rate

**Implementation Details**:
- **Technology**: Playwright-based web scraper with JavaScript rendering support
- **Batch Processing**: 16 parallel batches (1,000 records each, batch 16 with 147 records)
- **Execution Time**: ~40 hours total across batches 1-16
- **Success Rate**: 14,749 successful / 15,147 total (97.4%)
- **Failed Records**: 398 (primarily F-series ADEA-PASS dental programs not in ETS database)

**Output Files** (outputs/ directory):
1. **toefl_di_programs_fy26_successful.csv** (1.4M)
   - 14,749 validated TOEFL-accepting institutions
   - Columns: DI Code, Organization Name, Org Type, Country, Official Name from ETS
   - Confirmed matches between Galvanize data and ETS database

2. **toefl_di_programs_fy26_failed.csv** (26K)
   - 398 records where DI code lookup failed
   - Most are dental schools (F-codes) not in ETS TOEFL database
   - Useful for data quality analysis

3. **Individual batch files** (batch_01.csv through batch_16.csv)
   - Preserved for audit trail and incremental processing

**Key Scripts** (stagehand-workflow/):
1. **ets_scraper.py** - Main scraper with retry logic and rate limiting
2. **merge_batches.py** - Combines all batches and splits success/failure
3. **check_progress.sh** - Real-time batch monitoring with ETA calculations
4. **ielts_analyzer.py** - Started (for future IELTS scraping)

### Duolingo English Test Scraping (COMPLETED ✅)
**Status**: All 403 pages scraped with 100% success rate

**Implementation Details**:
- **Technology**: Playwright-based pagination scraper
- **Pagination Handling**: 403 pages (10 institutions per page)
- **Execution Time**: 44.8 minutes for full scrape
- **Success Rate**: 100% (all pages successfully scraped, 4,018 unique institutions)
- **Scraping Strategy**: Pagination via right arrow button clicks (SVG path detection)

**Output Files** (outputs/ directory):
1. **duolingo_orgs_canonical.csv**
   - 4,018 unique institutions (deduplicated by name + location)
   - Columns: organisation_name, location_text, first_seen_at, crawl_run_id
   - Global coverage across 100+ countries

2. **mappings/duolingo_orgs_raw.jsonl** and **mappings/duolingo_orgs_raw.csv**
   - Raw scrape data with page tracking
   - Preserves all metadata for audit trail

**Key Scripts** (scripts/):
1. **duolingo_scrape_accepting_institutions.py** - Main pagination scraper
2. **debug_duolingo_page.py** - Page structure debugging tool

**Key Features**:
- Obfuscated CSS class handling (div._2uvgE, h3._2PQ62, p.MXncZ)
- Manual selector override capability via --selectors flag
- Pilot mode for testing (--pilot flag for first 10 pages)
- Rate limiting (2-4 second delays between page clicks)

### IELTS Scraping (COMPLETED ✅)
**Status**: All 1,577 pages scraped with 100% success rate

**Implementation Details**:
- **Technology**: Playwright-based pagination scraper
- **Pagination Handling**: 1,577 pages (8 organization cards per page)
- **Success Rate**: 100% (all pages successfully scraped, 12,608 unique organizations)
- **Scraping Strategy**: Page parameter-based pagination with retry logic

**Output Files** (outputs/ directory):
1. **ielts_orgs_canonical.csv**
   - 12,608 unique organizations (deduplicated by name + type + location)
   - Columns: organisation_name, organisation_type, location_text, first_seen_at, crawl_run_id
   - Organization Types: Education, Employer, Government
   - Global coverage across 100+ countries

2. **mappings/ielts_orgs_raw.jsonl** and **mappings/ielts_orgs_raw.csv**
   - Raw scrape data with page tracking
   - Location components parsed (city, state, country)

**Key Scripts** (scripts/):
1. **ielts_scrape_who_accepts.py** - Main production scraper

**Key Features**:
- Organization type classification (Education, Employer, Government)
- Location parsing (city, state, country)
- Retry logic (3 attempts per page with 5-second backoff)
- CSS selectors: `.organisation-card`, `.organisation-card__title`, `.organisation-card__organisation-type`
- Rate limiting (2-4 second delays)

### PTE Academic Scraping (COMPLETED ✅)
**Status**: 3,894 institutions collected

**Output Files** (outputs/ directory):
1. **pte_organizations.csv**
   - 3,894 unique organizations
   - Columns: name, type, location
   - Global coverage (AUS, GBR, USA, CAN, FIN, NZL, etc.)

**Next Steps**:
- ETL pipeline to merge all 4 datasets (TOEFL 14,749 + IELTS 12,608 + Duolingo 4,018 + PTE 3,894 = **35,269 total records**)
- Fuzzy matching for cross-dataset deduplication (expected ~25,000-28,000 unique organizations)
- Populate unified database schema (organizations + org_test_acceptance tables)

## Development Workflow Rules

1. **Check TASKS.md first** - Always review current progress
2. **Update TASKS.md immediately** - Mark tasks complete as you work
3. **No new documentation** - Update existing 4 files only
4. **Preserve existing code** - FastAPI code in root directory is reference
5. **Test everything** - Each component must be tested before marking complete
6. **Data collection** - Use stagehand-workflow/ for scraping tasks

## Common Mistakes to Avoid

1. **DO NOT** create additional documentation files
2. **DO NOT** use "GlobalTestHub" - the product is "TestSelector.com"
3. **DO NOT** propose Next.js - decision is WordPress + Bricks
4. **DO NOT** exceed the 4-week timeline
5. **DO NOT** create complex architectures - keep it simple and proven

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