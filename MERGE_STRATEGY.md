# Branch Merge Strategy - elt-selector Project

**Date Created:** October 9, 2025
**Branches Involved:**
- `feature/three-path-quiz-flow` (YOUR BRANCH) - WordPress focus, folder restructure
- `origin/feature/improvements` (COLLEAGUE'S BRANCH) - Quiz logic, data collection

**Objective:** Preserve YOUR folder structure and WordPress work while integrating HER data collection and quiz improvements.

---

## Branch Divergence Analysis

### Your Branch: `feature/three-path-quiz-flow`
**Key Achievements:**
- ✅ **Folder Restructure**: Clean two-folder organization
  - `quiz_application/` - Complete quiz system
  - `wordpress-setup/` - WordPress site management
- ✅ **WordPress Site**: 10 pages deployed to production (testselector.com)
  - Homepage (Page ID: 47)
  - 4 Test Guides (TOEFL, IELTS, PTE, Duolingo)
  - 3 Supporting Pages (How It Works, About, Contact)
  - 2 Legal Pages (Privacy, Terms)
  - 4 Placeholder Pages (By Country, Comparisons, Blog, Cookie Policy)
- ✅ **Component-Based System**: Shared header/footer in `templates/_components/`
- ✅ **Nuclear CSS Strategy**: WordPress theme override system documented
- ✅ **Documentation Expansion**: 1,500+ lines in TECHNICAL_IMPLEMENTATION.md on WordPress integration

**File Locations:**
- `wordpress-setup/templates/homepage/home.html` - Production homepage
- `wordpress-setup/templates/test-guides/*.html` - 4 test guide pages
- `wordpress-setup/templates/_components/header.html` - Shared header
- `wordpress-setup/templates/_components/footer.html` - Shared footer
- `wordpress-setup/create_blank_template.py` - Core wrapper with nuclear CSS
- `wordpress-setup/update_all_pages_nuclear.py` - Batch deployment script

### Colleague's Branch: `origin/feature/improvements`
**Key Achievements:**
- ✅ **Data Collection**: 35,269 institutions scraped (97-100% success rates)
  - TOEFL: 14,749 records (`outputs/toefl_di_programs_fy26_successful.csv`)
  - IELTS: 12,608 records (`outputs/ielts_orgs_canonical.csv`)
  - Duolingo: 4,018 records (`outputs/duolingo_orgs_canonical.csv`)
  - PTE: 3,894 records (`outputs/pte_organizations.csv`)
- ✅ **Multi-Persona Quiz**: Student/Immigration/Professional flows
- ✅ **Unified Database Schema**: Complete PostgreSQL schema with many-to-many relationships
- ✅ **Stagehand Workflow**: Playwright-based scrapers
- ✅ **Node.js Dependencies**: Stagehand/AI SDK for scraping

**File Locations (Root-Level Structure):**
- `main.py` - FastAPI app at root level
- `recommendation_engine.py` - Core logic at root level
- `outputs/` - All scraped data (35,269 records)
- `stagehand-workflow/ets_scraper.py` - TOEFL scraper
- `scripts/duolingo_scrape_accepting_institutions.py` - Duolingo scraper
- `scripts/ielts_scrape_who_accepts.py` - IELTS scraper
- `data/TOEFL DI Programs FY26.xlsx` - Source data
- `node_modules/` - NPM dependencies for scrapers
- `package.json` - Node dependencies (Stagehand, Anthropic SDK, Playwright)

### Fundamental Conflict
**Folder Structure Incompatibility:**
- YOUR structure: `quiz_application/backend/main.py`
- HER structure: `main.py` (root level)

**Documentation Incompatibility:**
- YOUR docs: WordPress focus (1,500+ lines on integration)
- HER docs: Data collection focus (database schema, ETL pipeline)

---

## Merge Strategy Overview

### Phase 1: Code Integration (Sequential Cherry-Pick)
**DO NOT** use `git merge origin/feature/improvements` - will create 3,000+ line conflicts.

**Instead: Cherry-pick approach**

#### Step 1: Copy Data Assets
```bash
# From origin/feature/improvements branch
git checkout origin/feature/improvements

# Copy data directories (no conflicts with your structure)
cp -r outputs/ /tmp/
cp -r data/ /tmp/
cp -r stagehand-workflow/ /tmp/
cp -r scripts/*scrape*.py /tmp/
cp package.json /tmp/
cp package-lock.json /tmp/

# Return to your branch
git checkout feature/three-path-quiz-flow

# Paste data assets
cp -r /tmp/outputs/ .
cp -r /tmp/data/ .
cp -r /tmp/stagehand-workflow/ .
cp /tmp/*scrape*.py scripts/
cp /tmp/package.json .
cp /tmp/package-lock.json .

# Add to git
git add outputs/ data/ stagehand-workflow/ scripts/ package.json package-lock.json
git commit -m "feat: integrate data collection assets (35k institutions from feature/improvements)"
```

#### Step 2: Extract Quiz Logic
```bash
# Manually extract her improvements to quiz logic
git show origin/feature/improvements:main.py > /tmp/main_improvements.py
git show origin/feature/improvements:recommendation_engine.py > /tmp/recommendation_improvements.py

# Review and integrate into YOUR structure:
# /tmp/main_improvements.py → quiz_application/backend/main.py (manual merge)
# /tmp/recommendation_improvements.py → quiz_application/backend/recommendation_engine.py (manual merge)
```

**Key Files to Integrate:**
- Multi-persona quiz logic from her `main.py`
- Enhanced recommendation algorithm from her `recommendation_engine.py`
- Database schema updates (she has the complete unified schema)

#### Step 3: Update .gitignore
```bash
# Add Node.js ignores (she has node_modules/)
echo "node_modules/" >> .gitignore
echo "package-lock.json" >> .gitignore  # Optional: some teams commit this
```

---

## Phase 2: Documentation Merge (Manual Synthesis)

### File 1: CLAUDE.md Merge

**Strategy:** Keep YOUR structure, add HER data sections

**Sections to KEEP from YOUR branch:**
- ✅ Folder Structure Rules (quiz_application/ + wordpress-setup/)
- ✅ Current Implementation Status v0.6 (WordPress pages deployed)
- ✅ WordPress-Specific Lessons Learned (nuclear CSS, REST API patterns)
- ✅ Technology Stack (WordPress + FastAPI AJAX integration)

**Sections to ADD from HER branch:**
- ✅ Data Collection Progress (lines 454-559 in her CLAUDE.md)
  - TOEFL DI Scraping (COMPLETED)
  - Duolingo Scraping (COMPLETED)
  - IELTS Scraping (COMPLETED)
  - PTE Academic Scraping (COMPLETED)
- ✅ Unified Database Schema section (lines 426-453 in her CLAUDE.md)
- ✅ Stagehand workflow descriptions

**Merge Template:**
```markdown
## CRITICAL: Folder Structure Rules
[YOUR VERSION - Clean two-folder structure]

## 🎯 Current Implementation Status (v0.6 - October 2025)

### ✅ COMPLETED: WordPress Site Foundation
[YOUR VERSION - 10 pages deployed]

### ✅ COMPLETED: Data Collection (FROM feature/improvements)
**Status**: 35,269 institutions collected (97-100% success rates)

#### TOEFL DI Code Scraping (COMPLETED ✅)
[HER SECTION - lines 456-485 from her CLAUDE.md]

#### Duolingo English Test Scraping (COMPLETED ✅)
[HER SECTION - lines 486-515 from her CLAUDE.md]

#### IELTS Scraping (COMPLETED ✅)
[HER SECTION - lines 516-544 from her CLAUDE.md]

#### PTE Academic Scraping (COMPLETED ✅)
[HER SECTION - lines 545-559 from her CLAUDE.md]

## Unified Database Schema (FROM feature/improvements)
[HER SECTION - lines 426-453 from her CLAUDE.md]

## WordPress-Specific Lessons Learned
[YOUR VERSION - nuclear CSS strategy]
```

---

### File 2: TECHNICAL_IMPLEMENTATION.md Merge

**Strategy:** Keep YOUR WordPress guide (1,500 lines), add HER complete database schema

**Sections to KEEP from YOUR branch:**
- ✅ Section 1: System Architecture Overview (YOUR AJAX-based architecture)
- ✅ Section 2: AWS Infrastructure Design (YOUR EC2 details: 18.136.193.4)
- ✅ Section 6-7: WordPress Integration & Custom Page Development (YOUR 1,500 lines)
  - Creating Custom HTML Pages in WordPress (lines 656-1055)
  - Header/Footer Template Management (lines 1090-1366)
  - WordPress Quiz Integration (lines 1368-1658)

**Sections to REPLACE/ENHANCE from HER branch:**
- ✅ Section 3: Database Schema Design
  - HER version is COMPLETE with unified schema for 35k institutions
  - Many-to-many relationships properly documented
  - Her lines 110-207 from her TECHNICAL_IMPLEMENTATION.md
- ✅ Section 5: Quiz Engine
  - Add HER multi-persona flows
  - Her recommendation algorithm (backed by real data)
- ✅ Section 9: Data Collection & Management
  - HER ETL pipeline (lines 1178-1206 from her version)
  - Test provider data sources with actual scraping results

**Merge Template:**
```markdown
## 1. System Architecture Overview
[YOUR VERSION - WordPress + FastAPI AJAX integration]

## 2. AWS Infrastructure Design
[YOUR VERSION - EC2 t3a.nano at 18.136.193.4]

## 3. Database Schema Design (UPDATED with feature/improvements data)

### Unified PostgreSQL Database Schema
[HER VERSION - Complete schema with 35k institutions]
[Her lines 110-207 from TECHNICAL_IMPLEMENTATION.md]

Key tables:
- organizations (35,269 records merged from 4 sources)
- tests (TOEFL, IELTS, PTE, Duolingo)
- org_test_acceptance (many-to-many bridge)
- test_criteria (qualitative properties)
- visa_rules (immigration requirements)

## 4. API Design & Endpoints
[YOUR VERSION with HER enhancements to recommendation logic]

## 5. Quiz Engine
[MERGE: YOUR basic flow + HER multi-persona logic]

## 6-7. WordPress Integration
[YOUR VERSION - 1,500 lines stay INTACT]

## 9. Data Collection & Management (FROM feature/improvements)
[HER VERSION - ETL pipeline and scraping infrastructure]
```

---

### File 3: TASKS.md Merge

**Strategy:** Combine YOUR v0.6 progress with HER data completion status

**Sections to KEEP from YOUR branch:**
- ✅ Version Strategy (v0.6, v0.7, v1.0 breakdown)
- ✅ v0.6 Homepage Redesign & SEO Foundation (YOUR detailed checklist)
  - Design & Branding (lines 81-111)
  - Content Creation (lines 113-230)
  - Technical Implementation (lines 238-264)
  - SEO Implementation (lines 329-376)

**Sections to ADD from HER branch:**
- ✅ Data Collection Status (lines 717-811 from her TASKS.md)
  - All ✅ COMPLETED checkmarks for scrapers
  - ETL Pipeline tasks (lines 813-858 from her TASKS.md)
- ✅ Unified Database Schema tasks (lines 503-716 from her TASKS.md)

**Merge Template:**
```markdown
## 🎯 VERSION STRATEGY

### v0.6 - Homepage Redesign & SEO Foundation (🚧 ACTIVE)
[YOUR VERSION - 40% complete, WordPress infrastructure]

### v0.7 - Quiz Backend Refactor (📋 NEXT)
**Prerequisites COMPLETED (FROM feature/improvements):**
- ✅ Data Collection: 35,269 institutions
- ✅ Database Schema: Unified PostgreSQL design
- ⏳ ETL Pipeline: Merge to ~28,000 unique organizations

### v1.0 - Production MVP
[YOUR VERSION updated with HER data readiness]

---

## v0.6 HOMEPAGE REDESIGN & SEO FOUNDATION (WEEK 1)
[YOUR DETAILED CHECKLIST - lines 79-444 from YOUR TASKS.md]

---

## DATA COLLECTION & DATABASE (FROM feature/improvements)

### Day 3: Database Schema & Data Pipeline Setup (COMPLETED ✅)

#### Unified PostgreSQL Database Schema
[HER DETAILED TASKS - lines 503-716 from her TASKS.md]

#### Data Collection Infrastructure (ALL COMPLETED ✅)
✅ TOEFL scraper: 14,749 records (97.4% success rate)
  - File: outputs/toefl_di_programs_fy26_successful.csv
  - Scraper: stagehand-workflow/ets_scraper.py

✅ IELTS scraper: 12,608 records (100% success rate)
  - File: outputs/ielts_orgs_canonical.csv
  - Scraper: scripts/ielts_scrape_who_accepts.py

✅ Duolingo scraper: 4,018 records (100% success rate)
  - File: outputs/duolingo_orgs_canonical.csv
  - Scraper: scripts/duolingo_scrape_accepting_institutions.py

✅ PTE scraper: 3,894 records
  - File: outputs/pte_organizations.csv

**Total Raw Records**: 35,269 institutions

#### ETL Pipeline Implementation (IN PROGRESS)
[HER ETL TASKS - lines 813-858 from her TASKS.md]
⏳ Stage 1: Extract (✅ ALL DATA COLLECTED)
⏳ Stage 2: Transform (fuzzy matching pending)
⏳ Stage 3: Load (populate unified database)

---

## v0.7 QUIZ BACKEND REFACTOR (WEEK 2)
[ENHANCED with HER recommendation engine improvements]
```

---

### File 4: PRODUCT_REQUIREMENTS_DOCUMENT.md Merge

**Strategy:** Keep YOUR marketing strategy, add HER personas as enrichment

**Sections to KEEP from YOUR branch:**
- ✅ Executive Summary (YOUR version with anxiety-reducing positioning)
- ✅ Marketing Strategy & Implementation (YOUR comprehensive section)
  - Homepage Design Specification
  - SEO & Keyword Strategy
  - Brand Identity Specifications
  - Internal Linking Strategy

**Sections to ADD from HER branch:**
- ✅ User Personas (lines 12-95 from her PRD)
  - Academic Anna (grad school applicant)
  - Freshman Felix (undergrad student)
  - Career Clara (skilled immigration)
  - Doctor David (healthcare professional)
  - Parent Patricia (family immigration)
  - Engineer Emma (working professional)
- ✅ User Stories & Epics (lines 97-180+ from her PRD)
  - Epic 1: Quiz Experience
  - Epic 2: Test Recommendation Engine
  - Epic 3: Lead Capture & Conversion

**Merge Template:**
```markdown
## Executive Summary
[YOUR VERSION - anxiety-reducing approach vs competitor fear tactics]

## User Personas (FROM feature/improvements)
[HER DETAILED PERSONAS - 6 personas with demographics, pain points, quotes]

### Persona 1: Graduate School Applicant - "Academic Anna"
[HER SECTION - lines 14-26 from her PRD]

[... repeat for all 6 personas]

## User Stories & Epics (FROM feature/improvements)
[HER USER STORIES - lines 97-180+ from her PRD]

## Marketing Strategy & Implementation
[YOUR VERSION - comprehensive homepage design, SEO strategy]

## Data Requirements (UPDATED with feature/improvements)
**Status**: Data collection COMPLETE
- TOEFL: 14,749 institutions
- IELTS: 12,608 organizations
- Duolingo: 4,018 institutions
- PTE: 3,894 organizations
**Total**: 35,269 records ready for ETL
```

---

## Phase 3: Code Structure Migration

### Objective: Move her root-level code into YOUR quiz_application/ structure

**Current State (HER branch):**
```
elt-selector/
├── main.py                    # Root level
├── recommendation_engine.py   # Root level
└── database/                  # Root level
```

**Target State (YOUR structure):**
```
elt-selector/
└── quiz_application/
    └── backend/
        ├── main.py           # Move here
        ├── recommendation_engine.py  # Move here
        └── database/         # Move here
```

**Migration Steps:**
```bash
# 1. Checkout her branch to review code
git checkout origin/feature/improvements

# 2. Save her improvements to temp files
cp main.py /tmp/main_improvements.py
cp recommendation_engine.py /tmp/recommendation_improvements.py
cp -r database/ /tmp/database_improvements/

# 3. Return to your branch
git checkout feature/three-path-quiz-flow

# 4. Review differences and manually integrate
# Compare /tmp/main_improvements.py with quiz_application/backend/main.py
# Look for:
#   - Multi-persona quiz flows
#   - Enhanced recommendation logic
#   - Database query improvements

# 5. Manual merge (don't overwrite blindly)
# Use VS Code or diff tool to selectively integrate improvements
code --diff quiz_application/backend/main.py /tmp/main_improvements.py
code --diff quiz_application/backend/recommendation_engine.py /tmp/recommendation_improvements.py

# 6. Update imports after moving files
# Change: from recommendation_engine import ...
# To:     from quiz_application.backend.recommendation_engine import ...
```

**Key Functions to Extract from HER Code:**
- Multi-persona routing logic in `main.py`
- Enhanced recommendation algorithm in `recommendation_engine.py`
- Database schema scripts from `database/`

---

## Phase 4: Final Integration & Testing

### Step 1: Install Node.js Dependencies
```bash
# Her branch has package.json for Stagehand scrapers
npm install
```

### Step 2: Verify Data Files
```bash
# Confirm all scraped data is present
ls -lh outputs/
# Should show:
# - toefl_di_programs_fy26_successful.csv (14,749 records)
# - ielts_orgs_canonical.csv (12,608 records)
# - duolingo_orgs_canonical.csv (4,018 records)
# - pte_organizations.csv (3,894 records)
```

### Step 3: Update Requirements
```bash
# Check if her requirements.txt has new dependencies
git show origin/feature/improvements:requirements.txt > /tmp/requirements_improvements.txt
diff quiz_application/backend/requirements.txt /tmp/requirements_improvements.txt

# Add any missing dependencies
```

### Step 4: Test Quiz Backend
```bash
# Run her improved quiz logic in your structure
cd quiz_application/backend
python main.py

# Verify:
# - Multi-persona flows work
# - Recommendation engine returns results
# - Database connections successful
```

### Step 5: Commit Merged Work
```bash
git add .
git commit -m "feat: merge feature/improvements data and quiz logic

- Integrated 35,269 institution records (TOEFL/IELTS/PTE/Duolingo)
- Added multi-persona quiz flows (student/immigration/professional)
- Enhanced recommendation algorithm with real data
- Preserved WordPress structure and v0.6 progress
- Updated documentation to reflect combined progress

Data sources:
- TOEFL: 14,749 records (outputs/toefl_di_programs_fy26_successful.csv)
- IELTS: 12,608 records (outputs/ielts_orgs_canonical.csv)
- Duolingo: 4,018 records (outputs/duolingo_orgs_canonical.csv)
- PTE: 3,894 records (outputs/pte_organizations.csv)

Co-authored-by: [Colleague Name] <colleague@email.com>"
```

---

## Critical Decision Points

### Decision 1: Which main.py to keep?
**Answer:** YOUR structure (`quiz_application/backend/main.py`)
**Action:** Manually merge HER improvements into YOUR file

### Decision 2: Which database schema to use?
**Answer:** HER schema (she has the actual data and unified design)
**Action:** Replace YOUR schema section in TECHNICAL_IMPLEMENTATION.md with HERS

### Decision 3: Which folder structure is authoritative?
**Answer:** YOUR structure (`quiz_application/` + `wordpress-setup/`)
**Action:** Move HER root-level files into YOUR structure

### Decision 4: What to do with node_modules/?
**Answer:** Add to .gitignore, don't commit (43,000+ files)
**Action:** Keep package.json, ignore node_modules/

---

## Risk Assessment

### Low Risk (Safe to Merge)
- ✅ Data files (outputs/) - no conflicts
- ✅ Scraper scripts (stagehand-workflow/, scripts/) - no conflicts
- ✅ Package.json - no conflicts with your structure

### Medium Risk (Manual Review Required)
- ⚠️ recommendation_engine.py - compare logic improvements
- ⚠️ Database schema - adopt HER version (better)
- ⚠️ TASKS.md - merge completed items from both

### High Risk (Careful Integration Needed)
- 🔴 main.py - routing logic, quiz flows (manual merge)
- 🔴 TECHNICAL_IMPLEMENTATION.md - 1,500+ line differences
- 🔴 CLAUDE.md - different focus areas (WordPress vs data)

---

## Success Criteria

**Merge is successful when:**
1. ✅ All 35,269 institution records present in outputs/ (COMPLETE - Commit c4d3519)
2. ✅ YOUR folder structure intact (quiz_application/ + wordpress-setup/) (COMPLETE - Commit 28f9d7c)
3. ✅ YOUR WordPress work preserved (10 pages, components) (COMPLETE - No changes to wordpress-setup/)
4. ⏳ HER multi-persona quiz logic integrated (PENDING - recommendation_engine.py in progress)
5. ⏳ HER recommendation algorithm improvements merged (PENDING - main.py QuizResponse model partial)
6. ✅ HER database schema adopted (unified with many-to-many) (COMPLETE - Commit 5b79a55)
7. ✅ Documentation reflects BOTH contributions accurately (COMPLETE - Commits ff017eb, 5b79a55, 6130a2e, a093e81)
8. ⏳ Backend runs successfully with improved logic (PENDING - code integration incomplete)
9. ✅ No git conflicts remaining (COMPLETE - clean cherry-pick approach)

---

## File-by-File Merge Checklist

### Documentation Files (4 files)
- [x] CLAUDE.md - Merge YOUR structure + HER data sections (Commit ff017eb)
- [x] TECHNICAL_IMPLEMENTATION.md - Keep YOUR WordPress guide + HER schema (Commits 5b79a55, 6130a2e)
- [x] TASKS.md - Combine YOUR v0.6 progress + HER data completion (Commit a093e81)
- [x] PRODUCT_REQUIREMENTS_DOCUMENT.md - No merge needed (current PRD already contains all content from both branches)

### Code Files (Manual Integration)
- [ ] quiz_application/backend/main.py - Integrate HER multi-persona logic
- [ ] quiz_application/backend/recommendation_engine.py - Merge HER improvements
- [ ] quiz_application/backend/database/ - Update schema to HER version

### Data Assets (Direct Copy)
- [x] outputs/ - Copy all CSV files (35,269 records) (Commit c4d3519)
- [x] data/ - Copy TOEFL DI Programs FY26.xlsx (Commit 28f9d7c - moved to quiz_application/data/)
- [x] stagehand-workflow/ - Copy all scraper scripts (Commit c4d3519)
- [x] scripts/ - Copy scraping utilities (Commit 28f9d7c - moved to quiz_application/scripts/)

### Configuration Files
- [x] package.json - Copy for Node.js dependencies (Commit c4d3519)
- [x] .gitignore - Add node_modules/, *.db, *.sqlite3 (Commit c4d3519)

---

## Timeline Estimate

**Total Merge Time: 1-2 days**

- **Hour 1-2:** Documentation merge (4 files)
- **Hour 3-4:** Code review and comparison
- **Hour 5-6:** Manual integration of quiz logic
- **Hour 7-8:** Data asset copying and verification
- **Day 2:** Testing, debugging, final validation

---

## Post-Merge Next Steps

1. **ETL Pipeline:** Run her ETL to merge 35,269 → ~28,000 unique organizations
2. **Database Population:** Load unified data into PostgreSQL
3. **WordPress v0.7:** Complete remaining SEO tasks
4. **Quiz Integration:** Connect improved backend to WordPress frontend
5. **Testing:** End-to-end validation with real data

---

## Contact & Coordination

**Before Starting Merge:**
- [ ] Discuss with colleague which improvements she considers most critical
- [ ] Confirm she's not actively pushing to feature/improvements
- [ ] Agree on who owns which sections post-merge
- [ ] Set up pair programming session for main.py integration

**During Merge:**
- [ ] Commit frequently with descriptive messages
- [ ] Test backend after each major integration
- [ ] Keep colleague informed of progress

**After Merge:**
- [ ] Demo combined system to colleague
- [ ] Update team on new unified structure
- [ ] Plan v0.7 backend refactor together

---

## Appendix: Branch Comparison

### Commits Unique to YOUR Branch (20 commits)
```
7e473e2 - fix: Make header sticky across all pages
f2d0875 - docs: Update TASKS.md and CLAUDE.md with completed v0.6 work
c5da6f8 - feat: Add header/footer to placeholder pages
c10c324 - feat: Complete site structure with consistent header/footer
fd681cb - Complete v0.6 SEO implementation
a242d2a - Complete v0.6 homepage redesign and test guide pages
[...14 more commits]
```

### Commits Unique to HER Branch (3 commits)
```
6254881 - feat: complete IELTS and PTE data collection, update all documentation
703c74c - feat: Complete TOEFL data collection and multi-persona implementation
42137ab - Backup: Student-only workflow before multi-persona implementation
```

### Common Ancestor
```
38d282f - Add Bitbucket setup script for deployment automation
```

**Divergence Point:** Both branches split from `38d282f` and went different directions:
- YOU: WordPress frontend (20 commits)
- HER: Data backend (3 massive commits)

---

**END OF MERGE STRATEGY DOCUMENT**

*Last Updated: October 9, 2025*
*Document Owner: Development Team*
*Next Review: After merge completion*
