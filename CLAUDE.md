# CLAUDE.md - TestSelector.com Project Constraints

## Table of Contents

1. [Critical: Folder Structure Rules](#critical-folder-structure-rules)
   - Documentation Files (Root Level)
   - Project Folders (Clean Structure)

2. [Current Implementation Status (v0.6)](#-current-implementation-status-v06---october-2025)
   - WordPress Site Status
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

12. [Development Workflow Rules](#development-workflow-rules)

13. [Common Mistakes to Avoid](#common-mistakes-to-avoid)

14. [WordPress-Specific Lessons Learned](#wordpress-specific-lessons-learned)
    - Critical Issues Solved
    - WordPress REST API Patterns
    - Key WordPress Files

15. [Quality Standards](#quality-standards)
    - Code Quality
    - Performance Standards

16. [Security Requirements](#security-requirements)
    - WordPress Security
    - API Security

17. [AI Agent Usage Guidelines](#ai-agent-usage-guidelines)
    - When to Use Specialized Agents
    - Data Integrity Rules

18. [Communication Style](#communication-style)

19. [Success Criteria](#success-criteria)

---

## CRITICAL: Folder Structure Rules

### Documentation Files (Root Level)
**ONLY these 4 documentation files should exist at the root:**
1. `PRODUCT_REQUIREMENTS_DOCUMENT.md` - Complete business requirements
2. `TECHNICAL_IMPLEMENTATION.md` - Technical architecture and implementation details  
3. `TASKS.md` - Granular task checklist with daily breakdowns
4. `CLAUDE.md` - This file (project constraints and guidance)

### Project Folders (Clean Structure - October 2025)
```
elt-selector/
│
├── quiz_application/         # 🎯 Complete quiz system (backend + frontend)
│   ├── backend/              # FastAPI application (quiz.testselector.com)
│   │   ├── main.py           # FastAPI app with quiz endpoints
│   │   ├── recommendation_engine.py  # Quiz logic and recommendations
│   │   └── requirements.txt  # Python dependencies
│   ├── static/               # Frontend assets (HTML/CSS/JS)
│   ├── database/             # Database schema files
│   ├── data/                 # Test requirements data
│   ├── tests/                # Test suite
│   ├── scripts/              # Deployment and utility scripts
│   └── run-tests.sh          # Test runner
│
├── wordpress-setup/          # ✅ WordPress site management
│   ├── create_blank_template.py       # Core wrapper with nuclear CSS
│   ├── update_all_pages_nuclear.py    # Batch page update utility
│   ├── assign_blank_template_auto.py  # Template assignment via REST API
│   ├── templates/            # Organized page HTML templates
│   │   ├── homepage/         # Homepage templates
│   │   │   └── home.html     # Production homepage (v4)
│   │   ├── test-guides/      # Test guide pages
│   │   │   ├── toefl.html    # TOEFL Academic guide
│   │   │   ├── ielts.html    # IELTS Academic guide
│   │   │   ├── pte.html      # PTE Academic guide
│   │   │   └── duolingo.html # Duolingo English Test guide
│   │   ├── supporting-pages/ # Legal and info pages
│   │   │   ├── privacy.html  # Privacy Policy
│   │   │   └── terms.html    # Terms of Service
│   │   └── archive/          # Historical versions and deprecated files
│   ├── .wp-credentials       # WordPress API credentials (gitignored)
│   └── README.md             # WordPress setup documentation
│
├── .gitignore                # Git ignore rules
├── CLAUDE.md                 # This file - Project context and constraints
├── PRODUCT_REQUIREMENTS_DOCUMENT.md  # Business requirements
├── TASKS.md                  # Task checklist and progress
├── TECHNICAL_IMPLEMENTATION.md       # Technical architecture
└── venv/                     # Python virtual environment (gitignored)
```

**Clean Two-Folder Structure:**
1. **quiz_application/** - Everything related to the quiz system (backend, frontend, data, tests)
2. **wordpress-setup/** - Everything related to WordPress site management

**Removed (Deprecated):**
- ~~`wordpress-plugin/`~~ - Old iframe-based plugin approach (NO LONGER USED)
- ~~`wordpress-integration.html`~~ - Old iframe embed code (deprecated)

**CRITICAL RULES:**
- **DO NOT delete any existing folders** - They contain working code
- **DO NOT create additional documentation** - Use only the 4 root files
- **DO NOT reorganize existing code** - Preserve current structure

## 🎯 Current Implementation Status (v0.6 - October 2025)

### ✅ COMPLETED: WordPress Site Foundation (testselector.com)
**Live Site**: https://testselector.com
**Status**: Production-ready content pages

**Implemented Pages:**
1. **Homepage** (Page ID: 47) - https://testselector.com
   - Hero section with gradient text "Find Your Perfect English Test in 60 Seconds"
   - Test comparison cards: TOEFL, IELTS, PTE, Duolingo English Test
   - "Take Quiz" CTA button linking to quiz.testselector.com
   - Full-width Tailwind CSS styling

2. **Privacy Policy** (Page ID: 49) - https://testselector.com/privacy-policy
   - Comprehensive GDPR-compliant privacy policy
   - Simple text-based layout with clear headings
   - Contact: privacy@testselector.com

3. **Terms of Service** (Page ID: 50) - https://testselector.com/terms-of-service
   - Detailed legal disclaimers and user responsibilities
   - Limitation of liability and affiliate disclosures
   - Contact: legal@testselector.com

**Technical Implementation:**
- **WordPress Theme**: Twenty Twenty-Five (default)
- **Custom Template**: `wp-custom-template-custom-template-blank` (created via WordPress admin)
- **Nuclear CSS Strategy**: Aggressive CSS overrides to completely hide WordPress theme elements
- **Gutenberg HTML Blocks**: All content wrapped in `<!-- wp:html -->` blocks to prevent wpautop corruption
- **Tailwind CSS**: Loaded via CDN (https://cdn.tailwindcss.com)
- **Custom Header**: Sticky header with TestSelector branding and "Take Quiz" button
- **Custom Footer**: Minimal footer with Privacy/Terms links and copyright

**WordPress REST API Integration:**
- Authentication: HTTP Basic Auth with WordPress application password
- Page updates: `POST /wp-json/wp/v2/pages/{id}` with content and template
- Template assignment: Separate API call to assign custom blank template
- Settings updates: `POST /wp-json/wp/v2/settings` for homepage configuration

**Scripts for WordPress Management:**
- `wordpress-setup/create_blank_template.py` - Core wrapper function with nuclear CSS
- `wordpress-setup/update_all_pages_nuclear.py` - Batch page update utility
- `wordpress-setup/assign_blank_template_auto.py` - Template assignment automation

### ✅ COMPLETED: v0.6 Homepage Redesign & Core Content (October 2025)
**Goal**: Transform homepage from static test comparison to anxiety-reducing decision tool
**Timeline**: Week 1 (7 days)
**Status**: ✅ COMPLETED - All pages deployed to production

**Completed Deliverables**:
1. ✅ **Homepage Redesign** (Page ID: 47) - https://testselector.com
   - 7-section emotional positioning layout
   - Nunito font, modern gradient buttons, strong section contrast
   - Myth-busting cards with 2x2 grid layout
   - Honest messaging about email collection and partner courses
   - Template: `wordpress-setup/templates/homepage/home.html`

2. ✅ **Test Guide Pages** (All deployed with complete 9-section structure):
   - **TOEFL Guide** (Page ID: 136) - https://testselector.com/toefl-guide/
   - **IELTS Guide** (Page ID: 137) - https://testselector.com/ielts-guide/
   - **PTE Guide** (Page ID: 138) - https://testselector.com/pte-guide/
   - **Duolingo Guide** (Page ID: 140) - https://testselector.com/duolingo-guide/
   - Templates: `wordpress-setup/templates/test-guides/`

3. ✅ **Supporting Pages**:
   - **How It Works** (Page ID: 168) - https://testselector.com/how-it-works/
   - **About** (Page ID: 170) - https://testselector.com/about/
   - **Contact** (Page ID: 172) - https://testselector.com/contact/
   - Privacy Policy (Page ID: 49)
   - Terms of Service (Page ID: 50)
   - Templates: `wordpress-setup/templates/supporting-pages/`

4. ✅ **Placeholder Pages** (for SEO structure):
   - **By Country** (Page ID: 174) - https://testselector.com/by-country/
   - **Comparisons** (Page ID: 175) - https://testselector.com/comparisons/
   - **Blog** (Page ID: 176) - https://testselector.com/blog/
   - **Cookie Policy** (Page ID: 177) - https://testselector.com/cookie-policy/
   - All with header/footer for consistent navigation

5. ✅ **404 Page Template**:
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

### ✅ COMPLETED: Site Structure Consistency (October 2025)
**All pages now have consistent structure:**
- Standardized header with logo and "Home" navigation
- Consistent footer across all pages (homepage, test guides, supporting pages)
- No HTML DOCTYPE wrappers (WordPress handles these)
- Tailwind CSS and Nunito font loaded consistently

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
- Migrate from SQLite to PostgreSQL
- Refactor endpoints to return JSON only (remove HTML rendering)
- Add Redis for session management
- Build standalone JavaScript quiz component for WordPress integration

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

## Development Workflow Rules

1. **Check TASKS.md first** - Always review current progress
2. **Update TASKS.md immediately** - Mark tasks complete as you work
3. **No new documentation** - Update existing 4 files only
4. **Preserve existing code** - FastAPI code in `/elt-selector/` is reference
5. **Test everything** - Each component must be tested before marking complete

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