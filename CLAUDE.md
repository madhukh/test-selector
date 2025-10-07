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
elt-selector/
├── backend/          # EXISTING - FastAPI application (DO NOT DELETE)
│   ├── main.py
│   ├── recommendation_engine.py
│   └── requirements.txt
├── static/          # EXISTING - Frontend assets (DO NOT DELETE)
├── database/        # EXISTING - Schema files (DO NOT DELETE)
├── data/           # EXISTING - Test acceptance data (DO NOT DELETE)
├── tests/          # EXISTING - Test suite (DO NOT DELETE)
├── wordpress/      # TO CREATE in Week 2 - Custom plugin
└── scripts/        # TO CREATE - Deployment utilities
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