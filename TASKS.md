# Tasks Checklist - TestSelector.com
# Living Document - Last Updated: Current Date

## ⚠️ CRITICAL REQUIREMENTS
- **Lead Capture**: Zoho Forms integration - MANDATORY before showing results (95% capture rate)
- **Galvanize Integration**: Display sister company courses prominently in results
- **Infrastructure**: AWS EC2/RDS/ElastiCache for backend (~$90/month)
- **Zoho Ecosystem**: Forms for capture, CRM for leads, Campaigns for WhatsApp/SMS
- **Lead Quality**: Zoho CRM scoring and segmentation for Galvanize sales team

## Legend
- ✅ Completed
- 🚧 In Progress
- ⏳ Pending
- ❌ Blocked
- 🔄 Revised
- 🔴 CRITICAL - Revenue impacting

---

## Phase 0: Pre-Development Setup (Day 0)

### Domain & Accounts
- ⏳ Purchase testselector.com domain from Namecheap/GoDaddy
- ⏳ Purchase testselector.io and testselector.net for brand protection
- ⏳ Set up CloudFlare account for CDN
- ⏳ Verify Hostinger account access and available resources
- 🔴 Set up AWS account with billing alerts
- 🔴 Configure AWS IAM roles and security policies
- ⏳ Set up SendGrid/Mailgun account for email services

### Development Environment
- ⏳ Clone existing FastAPI quiz code from elt-selector repository
- ⏳ Set up local WordPress development environment
- ⏳ Install Bricks Builder license on local environment
- ⏳ Create GitHub/GitLab repository for version control
- ⏳ Set up project management tool (Trello/Notion)

---

## Week 1: Foundation Setup (Days 1-7)

### Day 1-2: Infrastructure Setup

#### Hostinger Configuration
- ⏳ Point testselector.com DNS to Hostinger
- ⏳ Install WordPress on main domain
- ⏳ Configure SSL certificate via Let's Encrypt
- ⏳ Set up staging subdomain (staging.testselector.com)
- ⏳ Configure automated backups in Hostinger panel
- ⏳ Set up FTP/SFTP access for deployment

#### CloudFlare Setup
- ⏳ Add testselector.com to CloudFlare
- ⏳ Configure DNS records (A, CNAME, MX)
- ⏳ Set up page rules for caching
- ⏳ Configure SSL/TLS settings (Full Strict)
- ⏳ Enable Brotli compression
- ⏳ Set up firewall rules

### Day 3: Database Schema & Data Pipeline Setup

#### Unified PostgreSQL Database Schema
**Core Schema (Normalized with Many-to-Many Relationships)**:
- 🔴 Create organizations table (canonical institution database)
  - ⏳ Fields: org_id, canonical_name, org_type, country, region, website
  - ⏳ JSONB fields: data_sources, raw_names, metadata
  - ⏳ Indexes: country, org_type, full-text search on canonical_name
- 🔴 Create tests table (test metadata)
  - ⏳ Fields: test_id, test_name, test_category, delivery_modes
  - ⏳ JSONB fields: cost_by_country, score_range
  - ⏳ Fields: turnaround_time_days, validity_years
- 🔴 Create org_test_acceptance table (many-to-many bridge)
  - ⏳ Fields: acceptance_id, org_id, test_id, acceptance_status
  - ⏳ JSONB fields: minimum_score, program_specific_requirements
  - ⏳ Unique constraint: (org_id, test_id)
  - ⏳ Indexes: org_id, test_id
- 🔴 Create test_criteria table (qualitative properties)
  - ⏳ Fields: criteria_id, test_id, difficulty_level, speaking_mode
  - ⏳ JSONB field: suitability_scores
  - ⏳ Fields: test_duration_minutes, preparation_time_recommended_hours
- 🔴 Create visa_rules table (immigration eligibility)
  - ⏳ Fields: rule_id, country, visa_type, effective_date
  - ⏳ JSONB fields: accepted_tests, minimum_scores, point_values
  - ⏳ Index: country
- 🔴 Create user_profiles table (quiz data capture)
  - ⏳ Fields: profile_id, quiz_session_id, lead_id, goal_type
  - ⏳ Fields: destination_country, timeline_months, budget_usd
  - ⏳ JSONB fields: preferences, target_institutions
- 🔴 Create recommendations table (results & analytics)
  - ⏳ Fields: recommendation_id, profile_id, institutions_matched
  - ⏳ JSONB fields: ranked_tests, confidence_scores, rationale, partner_courses_shown
- 🔴 Create integration_partners table (CRM & analytics)
  - ⏳ Fields: partner_id, partner_name, partner_type, api_endpoint
  - ⏳ JSONB fields: commission_structure, courses

**Legacy Tables (Existing Lead Capture Workflow)**:
- 🔴 Create quiz_sessions table with JSONB answers field
- 🔴 Create leads table with email, mobile_number, whatsapp_consent
- 🔴 Create partner_courses table with commission rates
- 🔴 Create partner_clicks table for conversion tracking

**Database Administration**:
- ⏳ Set up all database indexes for performance
- ⏳ Create database backup procedures
- ⏳ Configure PostgreSQL 15+ with JSONB support

#### Data Collection Infrastructure
- ✅ Implement TOEFL scraper (including Jan 2025 format changes)
  - ✅ Production scraper in stagehand-workflow/ets_scraper.py
  - ✅ Batch processing system (16 batches, 15,147 records)
  - ✅ 97.4% success rate (14,749 validated records)
  - ✅ Output files in outputs/ directory
  - ✅ Merge script (merge_batches.py) completed
  - ✅ Progress monitoring (check_progress.sh)
- ✅ Implement Duolingo English Test scraper
  - ✅ Production scraper in scripts/duolingo_scrape_accepting_institutions.py
  - ✅ Pagination handling (403 pages scraped)
  - ✅ 100% success rate (4,018 unique institutions)
  - ✅ Deduplication by (name, location) tuple
  - ✅ JSONL and CSV output formats
  - ✅ Pilot mode and manual selector override capability
  - ✅ Execution time: 44.8 minutes for full scrape
- ✅ Implement IELTS scraper (Academic vs General)
  - ✅ Production scraper in scripts/ielts_scrape_who_accepts.py
  - ✅ Pagination handling (1,577 pages scraped, 8 cards per page)
  - ✅ 100% success rate (12,608 unique organizations)
  - ✅ Organization type classification (Education, Employer, Government)
  - ✅ Location parsing (city, state, country)
  - ✅ JSONL and CSV output formats
  - ✅ Retry logic and rate limiting
- ✅ Implement PTE Academic scraper
  - ✅ 3,894 organizations collected
  - ✅ Output file: outputs/pte_organizations.csv
  - ✅ Global coverage (AUS, GBR, USA, CAN, FIN, NZL, etc.)
- 🔴 Create test_format_versions table for tracking changes
- ⏳ Set up daily automated scraping cron jobs
- ✅ Implement data validation pipeline (built into scrapers)

#### ETL Pipeline Implementation
**Data Unification Pipeline (Merge 4 Test Datasets)** - ALL DATA COLLECTED ✅:
- ⏳ Stage 1: Extract - Load raw scraped data
  - ✅ TOEFL dataset ready (14,749 records)
  - ✅ IELTS dataset ready (12,608 records)
  - ✅ Duolingo dataset ready (4,018 records)
  - ✅ PTE dataset ready (3,894 records)
  - **Total raw records**: 35,269
- ⏳ Stage 2: Transform - Fuzzy match and deduplicate
  - ⏳ Implement Levenshtein distance matching (threshold: 85%)
  - ⏳ Group by country to reduce false matches
  - ⏳ Manual review for ambiguous cases (e.g., "MIT" variants)
  - ⏳ Generate canonical organization names
- ⏳ Stage 3: Load - Populate organizations table
  - ⏳ Insert deduplicated organizations with source mappings
  - ⏳ Set data_sources JSONB field (which tests accept each org)
  - ⏳ Set raw_names JSONB field (preserve original names)
  - ⏳ Infer org_type (university, government_body, etc.)
- ⏳ Stage 4: Populate org_test_acceptance bridge table
  - ⏳ Create many-to-many relationships
  - ⏳ Map organizations to accepted tests
  - ⏳ Estimated ~18,767+ acceptance relationships
- ⏳ Stage 5: Populate test metadata
  - ⏳ Insert 4 major tests (TOEFL, IELTS, PTE, Duolingo)
  - ⏳ Add cost_by_country, turnaround times, score ranges
  - ⏳ Populate test_criteria table with suitability scores
- ⏳ Stage 6: Validation and quality checks
  - ⏳ Run orphaned records check
  - ⏳ Verify coverage per test
  - ⏳ Generate data quality reports
  - ⏳ Document deduplication statistics

### Day 4: WordPress Configuration

#### Core WordPress Setup
- ✅ Configure WordPress settings:
  - ✅ General settings (site title: TestSelector, tagline set)
  - ✅ Permalink structure (Post name)
  - ⏳ Discussion settings (disable comments)
  - ⏳ Media settings (image sizes)
  - ⏳ User roles and capabilities
- ⏳ Install and activate Bricks Builder OR free alternative
- ⏳ Create child theme for customizations
- ⏳ Remove default WordPress content

#### Essential Plugin Installation
- ⏳ Consider ACF Pro ($49) OR use free ACF initially
- ⏳ Install free RankMath (skip Pro for now - saves $59)
- ✅ LiteSpeed Cache configured (saves $49 vs WP Rocket)
- ✅ Skip Fluent Forms (using Zoho Forms - saves $59)
- ✅ Install free plugins:
  - ✅ UpdraftPlus (backup)
  - ✅ Wordfence Security
  - ✅ WP Mail SMTP (installed, config pending)
  - ✅ Redirection (301 redirects)

### Day 5: Data Collection Setup

#### Test Data Collection
- ✅ Set up scrapers for test provider websites:
  - ✅ TOEFL (ETS) - COMPLETED (14,749 institutions scraped)
    - ✅ Source: https://www.ets.org/toefl destinations search
    - ✅ Data fields: DI Code, Organization Name, Type, Country, Official Name
    - ✅ Technology: Playwright-based batch scraper
    - ✅ Files: outputs/toefl_di_programs_fy26_successful.csv (1.4M)
    - ✅ Quality: 97.4% success rate
  - 🚧 IELTS (British Council) - IN PROGRESS
    - ✅ Page structure analyzer created
    - ⏳ Full scraper pending
  - ⏳ PTE (Pearson) - availability, pricing
  - ⏳ Duolingo - online format details
- ⏳ Create test format version tracking (TOEFL Jan 2025 changes)
- ⏳ Set up automated daily data updates
- ⏳ Validate and store test center locations

#### Immigration Data Collection
- ⏳ Compile visa requirements for 15 target countries:
  - ⏳ Tier 1: USA, UK, Canada, Australia, Germany
  - ⏳ Tier 2: Singapore, Japan, Ireland, Netherlands, France
  - ⏳ Tier 3: UAE, South Korea, Switzerland, New Zealand, Sweden
- ⏳ Map test scores to immigration points
- ⏳ Document visa category requirements
- ⏳ Create test validity period database

### Day 5-6: AWS Infrastructure & FastAPI Deployment

#### AWS Infrastructure Setup
- 🔴 Launch EC2 t3.small instance in us-east-1
- 🔴 Create RDS PostgreSQL db.t3.micro instance
- 🔴 Set up ElastiCache Redis cache.t3.micro
- 🔴 Configure Application Load Balancer
- 🔴 Set up CloudFront CDN distribution
- ⏳ Create S3 buckets for backups and assets
- ⏳ Configure VPC with public/private subnets
- ⏳ Set up security groups with restrictive rules
- ⏳ Configure auto-scaling (1 min, 3 max)
- ⏳ Set up CloudWatch monitoring and alerts

#### FastAPI Deployment on EC2
- 🔴 SSH into EC2 and install Python 3.11
- 🔴 Install PostgreSQL client and Redis client
- 🔴 Deploy FastAPI application code
- ⏳ Install Nginx as reverse proxy
- ⏳ Configure SSL with Certbot
- ⏳ Set up systemd service for FastAPI
- ⏳ Configure environment variables:
  - 🔴 DATABASE_URL (RDS endpoint)
  - 🔴 REDIS_URL (ElastiCache endpoint)
  - 🔴 SECRET_KEY
  - 🔴 GALVANIZE_API_KEY
  - 🔴 ETS_API_KEY
  - 🔴 WHATSAPP_API_KEY
  - ⏳ SENTRY_DSN

#### Backend Code Implementation
- 🔴 Implement QuizEngine class with adaptive questioning
- 🔴 Create mandatory lead capture wall logic:
  - 🔴 Block results until email + mobile provided
  - 🔴 Validate E.164 phone format
  - 🔴 Implement WhatsApp consent checkbox
- 🔴 Build RevenueOptimizer class:
  - 🔴 predict_conversion() method with ML scoring
  - 🔴 optimize_partner_selection() for commission maximization
  - 🔴 Expected revenue calculation per lead
- 🔴 Implement partner course matching:
  - 🔴 Match courses to test recommendations
  - 🔴 Filter by user budget and timeline
  - 🔴 Sort by expected revenue
- ⏳ Create API endpoints:
  - 🔴 POST /api/v1/quiz/start
  - 🔴 POST /api/v1/quiz/answer
  - 🔴 POST /api/v1/quiz/capture-lead (MANDATORY)
  - 🔴 GET /api/v1/quiz/results/{session_id}
  - 🔴 POST /api/v1/partners/track-click
  - 🔴 POST /api/v1/partners/conversion-webhook
  - ⏳ GET /api/v1/admin/leads/export
- ⏳ Configure CORS for testselector.com
- ⏳ Implement rate limiting (100 req/min)
- ⏳ Add comprehensive error handling
- ⏳ Test all API endpoints

### Day 7: WhatsApp/SMS Integration & Testing

#### WhatsApp Business API Setup
- 🔴 Create WhatsApp Business account
- 🔴 Get API access token
- 🔴 Create message templates:
  - 🔴 quiz_results_ready template
  - 🔴 study_tip template
  - 🔴 partner_offer template
  - 🔴 progress_checkin template
- 🔴 Implement MessagingAutomation class
- ⏳ Set up Twilio for SMS fallback
- ⏳ Create message scheduling system
- ⏳ Test message delivery

#### Integration Testing

- ⏳ Test WordPress installation
- ⏳ Verify FastAPI endpoints
- ⏳ Test database connections
- ⏳ Verify Redis caching
- ⏳ Test CORS configuration
- ⏳ Document any issues

---

## Week 2: Core Development (Days 8-14)

### Day 8-9: Custom WordPress Plugin Development

#### Plugin Structure Creation
- ⏳ Create testselector-integration plugin folder
- ⏳ Create main plugin file (testselector-integration.php)
- ⏳ Set up plugin header and metadata
- ⏳ Create folder structure:
  - ⏳ /includes (PHP classes)
  - ⏳ /admin (admin interface)
  - ⏳ /assets (CSS/JS)
  - ⏳ /templates (display templates)

#### Core Plugin Functionality
- 🔴 Create TestSelectorQuiz JavaScript class:
  - 🔴 Implement showLeadCaptureWall() method
  - 🔴 Block results until lead captured
  - 🔴 Phone number country code selector
  - 🔴 WhatsApp consent checkbox
- 🔴 Build results display with partner courses:
  - 🔴 Partner course cards with CTAs
  - 🔴 "Exclusive Offer" badges
  - 🔴 Tracking URLs for clicks
  - 🔴 "Start Free Trial" buttons
- ⏳ Create API client class for FastAPI
- ⏳ Implement AJAX handlers for quiz flow
- ⏳ Add conversion tracking pixels
- ⏳ Create admin dashboard for leads
- ⏳ Test lead capture wall blocking

### Day 10: Lead Capture Wall Implementation

#### Frontend Lead Capture Modal
- 🔴 Create uncloseable modal component
- 🔴 Design compelling copy: "One step away from your results!"
- 🔴 Implement email validation (real-time)
- 🔴 Add country code selector (15 countries)
- 🔴 Create mobile number formatter (E.164)
- 🔴 Add WhatsApp opt-in with incentive
- 🔴 Implement form submission via AJAX
- 🔴 Block results until successful submission
- 🔴 Show loading state during submission
- 🔴 Handle errors gracefully

### Day 11: Content Structure Setup

#### Custom Post Types
- ⏳ Create "Test Guide" post type
- ⏳ Create "Comparison" post type
- ⏳ Create "University Guide" post type
- ⏳ Set up taxonomies:
  - ⏳ Test Types (TOEFL, IELTS, PTE, etc.)
  - ⏳ Countries (USA, UK, Canada, etc.)
  - ⏳ Purpose (Study, Work, Immigration)
- ⏳ Configure permalinks for custom post types

#### ACF Field Groups
- ⏳ Create Test Guide fields:
  - ⏳ Test overview (textarea)
  - ⏳ Test format (select)
  - ⏳ Scoring system (repeater)
  - ⏳ Cost information (number)
  - ⏳ Validity period (text)
  - ⏳ Pros (repeater)
  - ⏳ Cons (repeater)
- ⏳ Create Comparison fields:
  - ⏳ Test A selection (post object)
  - ⏳ Test B selection (post object)
  - ⏳ Comparison table (flexible content)
  - ⏳ Winner declaration (radio)
- ⏳ Create schema markup fields

### Day 12: Partner Results Integration

#### Results Page with Partners
- 🔴 Design results layout with partner courses
- 🔴 Create partner course cards:
  - 🔴 Course name and logo
  - 🔴 Original price with discount
  - 🔴 "Exclusive Offer" badges
  - 🔴 Feature bullet points
  - 🔴 Prominent CTA buttons
- 🔴 Implement click tracking:
  - 🔴 Generate unique click_id
  - 🔴 Create tracking redirect URLs
  - 🔴 Record in partner_clicks table
- 🔴 Add trust signals:
  - 🔴 "Recommended by TestSelector"
  - 🔴 Partner ratings/reviews
  - 🔴 "10,000+ students enrolled"
- 🔴 Test partner link functionality

### Day 13: Bricks Templates Development

#### Homepage Template
- ⏳ Design hero section with quiz CTA
- ⏳ Add trust badges section
- ⏳ Create featured comparisons grid
- ⏳ Add recent guides carousel
- ⏳ Design newsletter signup section
- ⏳ Implement footer with links

#### Quiz Page Template
- ⏳ Create dedicated quiz page
- ⏳ Embed quiz using shortcode
- ⏳ Add supporting content sections
- ⏳ Design progress indicators
- ⏳ Add FAQ section below quiz

#### Content Templates
- ⏳ Design test guide single template
- ⏳ Create comparison page template
- ⏳ Build blog archive template
- ⏳ Design search results template
- ⏳ Create 404 error page

### Day 14: Frontend Polish

- ⏳ Implement responsive design
- ⏳ Add animations and transitions
- ⏳ Optimize images with WebP
- ⏳ Test on mobile devices
- ⏳ Fix any CSS issues
- ⏳ Browser compatibility testing

---

## Week 3: Content & SEO (Days 15-21)

### Day 15-16: SEO Foundation

#### Technical SEO Setup
- ⏳ Configure RankMath settings:
  - ⏳ General settings
  - ⏳ Titles & Meta
  - ⏳ Sitemap settings
  - ⏳ Schema markup
  - ⏳ Redirections
- ⏳ Create XML sitemap
- ⏳ Configure robots.txt
- ⏳ Set up breadcrumbs
- ⏳ Implement schema markup for:
  - ⏳ Organization
  - ⏳ FAQ
  - ⏳ Article
  - ⏳ Review

#### Analytics Setup
- ⏳ Create Google Analytics 4 property
- ⏳ Install GA4 tracking code
- ⏳ Set up conversion goals:
  - ⏳ Quiz completion
  - ⏳ Lead capture
  - ⏳ Partner clicks
- ⏳ Create Google Search Console account
- ⏳ Verify domain ownership
- ⏳ Submit sitemap to GSC

### Day 17-18: Initial Content Creation

#### Test Guide Articles (5 core guides)
- ⏳ TOEFL Complete Guide (2000+ words)
- ⏳ IELTS Complete Guide (2000+ words)
- ⏳ PTE Complete Guide (2000+ words)
- ⏳ Duolingo English Test Guide (2000+ words)
- ⏳ Cambridge English Guide (2000+ words)

#### Comparison Articles (5 comparisons)
- ⏳ TOEFL vs IELTS: Complete Comparison
- ⏳ PTE vs IELTS: Which is Better?
- ⏳ Duolingo vs TOEFL: Quick Guide
- ⏳ IELTS UKVI vs Regular IELTS
- ⏳ Best Test for USA Universities

### Day 19-20: Country-Specific Content

#### Country Guides (5 countries)
- ⏳ English Tests for USA (guide)
- ⏳ English Tests for UK (guide)
- ⏳ English Tests for Canada (guide)
- ⏳ English Tests for Australia (guide)
- ⏳ English Tests for Europe (guide)

#### Supporting Pages
- ⏳ About Us page
- ⏳ Contact page
- ⏳ Privacy Policy
- ⏳ Terms of Service
- ⏳ Cookie Policy

### Day 21: Email Marketing Setup

#### Email Service Configuration
- ⏳ Set up SendGrid/Mailgun account
- ⏳ Verify domain for email sending
- ⏳ Configure WP Mail SMTP plugin
- ⏳ Test email delivery

#### Email Templates
- ⏳ Create welcome email template
- ⏳ Design quiz results email
- ⏳ Build follow-up email sequence (3 emails)
- ⏳ Create partner offer email
- ⏳ Set up automated workflows

---

## Week 4: Integration & Launch (Days 22-28)

### Day 22-23: Galvanize Integration (Sister Company)

#### Simplified Galvanize Integration
- ⏳ Direct API access to Galvanize course catalog
- ⏳ Import course data:
  - ⏳ TOEFL Complete ($499)
  - ⏳ IELTS Mastery ($599)
  - ⏳ GRE courses
- ⏳ Simple internal tracking (no complex commission)
- ⏳ Direct course links (no third-party tracking)
- ⏳ Shared lead database access
- ⏳ Test course display in results

#### ETS & Future Partners (Lower Priority)
- ⏳ ETS discount code integration
- ⏳ Basic tracking for ETS registrations
- ⏳ Future partner research:
  - ⏳ PTE preparation providers
  - ⏳ Duolingo English Test prep
  - ⏳ OET healthcare preparation
- ⏳ Simple partner onboarding template

### Day 24: Machine Learning & Lead Scoring

#### Lead Scoring Implementation
- 🔴 Create lead scoring algorithm:
  - 🔴 Quiz completion speed (weight: 20%)
  - 🔴 Goal type match (weight: 30%)
  - 🔴 Timeline urgency (weight: 25%)
  - 🔴 Budget indication (weight: 15%)
  - 🔴 Mobile verification (weight: 10%)
- 🔴 Implement ML conversion predictor:
  - 🔴 Historical conversion data analysis
  - 🔴 Feature engineering for predictions
  - 🔴 A/B test model variations
- 🔴 Create lead quality dashboard
- ⏳ Set up lead scoring webhooks
- ⏳ Export high-score leads to partners

### Day 25: Performance Optimization

#### WordPress Optimization
- ⏳ Configure WP Rocket:
  - ⏳ Enable page caching
  - ⏳ Minify CSS/JS
  - ⏳ Enable lazy loading
  - ⏳ Optimize database
- ⏳ Optimize images:
  - ⏳ Convert to WebP format
  - ⏳ Compress existing images
  - ⏳ Set proper dimensions
- ⏳ Enable Brotli compression
- ⏳ Configure browser caching

#### Speed Testing
- ⏳ Test with Google PageSpeed Insights
- ⏳ Check Core Web Vitals
- ⏳ Test with GTmetrix
- ⏳ Optimize for mobile speed
- ⏳ Fix any performance issues

### Day 26: Load Testing & Revenue Validation

#### Load Testing
- 🔴 Test with 10,000 concurrent quiz sessions
- 🔴 Verify lead capture under load
- 🔴 Test partner click tracking accuracy
- ⏳ Monitor database performance
- ⏳ Check Redis cache hit rates
- ⏳ Verify auto-scaling triggers

#### Revenue Flow Testing
- 🔴 Test complete conversion funnel:
  - 🔴 Quiz → Lead capture → Results → Partner click
  - 🔴 Verify commission calculation
  - 🔴 Test webhook notifications
- 🔴 Validate WhatsApp message delivery
- ⏳ Test email follow-up sequences
- ⏳ Verify analytics tracking

#### Security Hardening
- ⏳ Configure Wordfence settings
- ⏳ Set up firewall rules
- ⏳ Enable brute force protection
- ⏳ Hide WordPress version
- ⏳ Secure wp-config.php
- ⏳ Set file permissions

#### Comprehensive Testing
- ⏳ Test quiz flow (all 7 steps)
- ⏳ Test lead capture
- ⏳ Verify email delivery
- ⏳ Test partner links
- ⏳ Check mobile responsiveness
- ⏳ Cross-browser testing:
  - ⏳ Chrome
  - ⏳ Firefox
  - ⏳ Safari
  - ⏳ Edge
- ⏳ Load testing (100 concurrent users)

### Day 27: Pre-Launch Checklist

#### Final Preparations
- ⏳ Review all content for errors
- ⏳ Check all internal links
- ⏳ Verify external links
- ⏳ Test contact forms
- ⏳ Verify analytics tracking
- ⏳ Check meta descriptions
- ⏳ Review schema markup
- ⏳ Test 301 redirects
- ⏳ Verify SSL certificate
- ⏳ Check backup system

#### Documentation
- ⏳ Document admin credentials
- ⏳ Create user guide for quiz
- ⏳ Document API endpoints
- ⏳ Create troubleshooting guide
- ⏳ Prepare launch announcement

### Day 28: Launch Day

#### Pre-Launch Validation
- 🔴 Confirm lead capture wall blocks results
- 🔴 Test complete conversion funnel
- 🔴 Verify partner tracking works
- 🔴 Check WhatsApp messages sending
- 🔴 Validate commission tracking
- ⏳ Run final load test

#### Launch Tasks
- 🔴 Enable production mode
- 🔴 Activate partner webhooks
- 🔴 Start WhatsApp campaigns
- ⏳ Submit sitemaps to search engines
- ⏳ Begin paid traffic campaigns
- ⏳ Monitor real-time analytics
- ⏳ Track first conversions
- ⏳ Monitor AWS auto-scaling
- ⏳ Be ready for quick fixes

---

## Post-Launch Tasks (Week 5+)

### Week 5: Revenue Optimization & Scaling

#### Lead Quality & Conversion Optimization
- 🔴 Analyze lead-to-sale conversion rates
- 🔴 A/B test partner course placements
- 🔴 Optimize lead scoring algorithm
- 🔴 Test different commission structures
- ⏳ Implement lead nurturing campaigns
- ⏳ Create retargeting pixel strategy

#### Data Maintenance & Updates
- 🔴 Monitor TOEFL January 2025 format transition
- 🔴 Update test pricing for 15 countries
- ⏳ Verify test center availability
- ⏳ Track immigration policy changes
- ⏳ Monthly immigration requirement updates:
  - ⏳ Check visa policy changes
  - ⏳ Update score requirements
  - ⏳ Add new visa categories
- ⏳ Quarterly university requirement updates:
  - ⏳ Update admission requirements
  - ⏳ Add new partner universities
  - ⏳ Verify program-specific needs

#### Performance Monitoring
- ⏳ Monitor site speed daily
- ⏳ Check error logs
- ⏳ Review 404 errors
- ⏳ Monitor conversion rates
- ⏳ Analyze user behavior
- ⏳ Fix identified issues

#### Content Expansion
- ⏳ Publish 5 new articles
- ⏳ Update existing content
- ⏳ Add more comparisons
- ⏳ Create video content
- ⏳ Build backlinks

### Week 6-8: Growth & Lead Quality Optimization

#### Galvanize Course Optimization
- 🔴 A/B test course placement in results
- 🔴 Optimize course descriptions for conversion
- 🔴 Create course-specific landing pages
- 🔴 Add student testimonials from Galvanize
- ⏳ Implement course recommendation algorithm
- ⏳ Add course preview functionality

#### Conversion Rate Optimization
- 🔴 A/B test lead capture wall designs
- 🔴 Test different WhatsApp opt-in incentives
- 🔴 Optimize partner course placement
- 🔴 Test urgency/scarcity in CTAs
- ⏳ Implement exit-intent popups
- ⏳ Create lead magnet downloads

#### SEO & Traffic Growth
- ⏳ Target 500K monthly visitors goal
- ⏳ Create 100+ long-tail keyword pages
- ⏳ Build backlinks from education sites
- ⏳ Launch YouTube channel for test tips
- ⏳ Reddit community engagement

---

## Ongoing Monthly Tasks

### Lead Quality & Galvanize Performance (PRIORITY)
- 🔴 Track lead quality for Galvanize sales
- 🔴 Monitor lead-to-enrollment conversion
- 🔴 Analyze course click-through rates
- 🔴 Review lead scoring accuracy
- 🔴 Calculate cost per qualified lead
- 🔴 Weekly sync with Galvanize team
- ⏳ Optimize lead handoff process
- ⏳ Refine lead qualification criteria

### Lead Management
- 🔴 Monitor lead capture rate (target 95%)
- 🔴 Track WhatsApp opt-in rate (target 40%)
- 🔴 Analyze lead-to-sale conversion
- 🔴 Segment leads by quality score
- ⏳ Export leads for partners
- ⏳ Clean duplicate/invalid leads

### Content & SEO
- ⏳ Publish 20 new articles/month
- ⏳ Update test format changes
- ⏳ Monitor keyword rankings
- ⏳ Track organic traffic growth
- ⏳ Competitor content analysis

### Technical Maintenance
- ⏳ AWS cost monitoring (target <$90)
- ⏳ Database performance tuning
- ⏳ API response time optimization
- ⏳ Security patches and updates
- ⏳ Backup verification

---

## Critical Dependencies & Revenue Path

### Revenue-Critical Path (MUST HAVE)
1. **AWS Infrastructure** → Scalable backend
2. **Lead Capture Wall** → 95% capture rate
3. **Galvanize Integration** → Sister company courses
4. **WhatsApp/SMS** → Lead nurturing
5. **Lead Scoring** → Quality leads for Galvanize

### Supporting Infrastructure
6. **Domain purchase** → Brand presence
7. **WordPress/Hostinger** → Content platform
8. **SEO Content** → Organic traffic
9. **Email Marketing** → Follow-up campaigns

---

## Revenue Protection & Risk Mitigation

### Revenue Protection
- 🔴 Implement commission tracking redundancy
- 🔴 Create lead backup system
- 🔴 Monitor partner API uptime
- 🔴 Track conversion anomalies
- ⏳ Set up revenue alerts
- ⏳ Create commission reconciliation process

## Technical Risk Mitigation

### Backup Plans
- ⏳ Daily automated backups
- ⏳ Test restore procedure
- ⏳ Document rollback process
- ⏳ Keep staging site updated

### Monitoring Setup
- ⏳ UptimeRobot configuration
- ⏳ Error tracking (Sentry)
- ⏳ Performance monitoring
- ⏳ Security monitoring

---

## Completed Milestones 🎉

### TOEFL DI Code Data Collection (October 2025) ✅

**Achievement**: Successfully scraped and validated 14,749 TOEFL-accepting institutions from ETS database

**Technical Implementation**:
- **Tool**: Playwright-based web scraper (Python)
- **Location**: stagehand-workflow/ets_scraper.py
- **Batch Processing**: 16 parallel batches (1,000 records each)
- **Execution**: ~40 hours total runtime
- **Success Rate**: 97.4% (14,749 successful / 15,147 total)

**Deliverables**:
1. **outputs/toefl_di_programs_fy26_successful.csv** (1.4M)
   - 14,749 validated institution records
   - Fields: DI Code, Organization Name, Org Type, Country, Official ETS Name
   - Global coverage across 100+ countries

2. **outputs/toefl_di_programs_fy26_failed.csv** (26K)
   - 398 failed lookups (primarily dental schools not in TOEFL database)
   - Useful for data quality analysis

3. **Individual batch files** (outputs/toefl_di_programs_fy26_batch_01.csv through batch_16.csv)
   - Preserved for audit trail
   - Incremental processing capability

**Supporting Scripts**:
- `stagehand-workflow/ets_scraper.py` - Main production scraper
- `stagehand-workflow/merge_batches.py` - Batch consolidation
- `stagehand-workflow/check_progress.sh` - Real-time monitoring
- `stagehand-workflow/ielts_analyzer.py` - Started (IELTS preparation)

**Key Features**:
- JavaScript rendering support (Playwright)
- Intelligent retry logic (3 attempts per record)
- Rate limiting (2-4 second delays)
- Multiple search strategies (full name, short name, DI code)
- Comprehensive logging (outputs/logs/ets_scraper.log)
- Parallel batch execution (6 batches simultaneously)
- Real-time progress monitoring with ETA calculations

**Data Quality**:
- 97.4% match rate between Galvanize DI codes and ETS database
- Failed records documented and analyzed
- Primarily F-series codes (ADEA-PASS dental) not in ETS TOEFL database
- Data validated against official ETS source

---

### Duolingo English Test Accepting Institutions (October 2025) ✅

**Achievement**: Successfully scraped 4,018 unique Duolingo-accepting institutions from official website

**Technical Implementation**:
- **Tool**: Playwright-based pagination scraper (Python)
- **Location**: scripts/duolingo_scrape_accepting_institutions.py
- **Pagination**: 403 pages scraped (10 institutions per page)
- **Execution**: 44.8 minutes total runtime
- **Success Rate**: 100% (all 403 pages successfully scraped)

**Deliverables**:
1. **outputs/duolingo_orgs_canonical.csv** (canonical deduplicated file)
   - 4,018 unique institution records
   - Fields: organisation_name, location_text, first_seen_at, crawl_run_id
   - Global coverage across 100+ countries

2. **outputs/mappings/duolingo_orgs_raw.jsonl** (raw scrape data)
   - Complete scrape history with page tracking
   - Preserves all metadata for audit trail

3. **outputs/mappings/duolingo_orgs_raw.csv** (raw scrape data in CSV format)
   - Same data as JSONL for easier analysis

**Supporting Scripts**:
- `scripts/duolingo_scrape_accepting_institutions.py` - Main production scraper
- `scripts/debug_duolingo_page.py` - Page structure debugging tool

**Key Features**:
- Pagination handling (403 pages via right arrow button clicks)
- Obfuscated CSS class detection (div._2uvgE, h3._2PQ62, p.MXncZ)
- Manual selector override capability
- Deduplication by (name, location) tuple
- JSONL and CSV dual output formats
- Pilot mode for testing (--pilot flag)
- Rate limiting (2-4 second delays between pages)
- Comprehensive logging (outputs/logs/duolingo_full_scrape.log)

**Data Quality**:
- 100% page coverage (all 403 pages scraped)
- 4,018 unique institutions after deduplication
- Zero errors during full scrape
- Proper handling of obfuscated CSS classes
- Location text extracted for country mapping

**Scraper Execution**:
```bash
# Pilot mode (first 10 pages)
python3 scripts/duolingo_scrape_accepting_institutions.py --pilot --selectors 'div._2uvgE,h3._2PQ62,p.MXncZ'

# Full scrape (all 403 pages) - background execution
nohup python3 scripts/duolingo_scrape_accepting_institutions.py --selectors 'div._2uvgE,h3._2PQ62,p.MXncZ' > outputs/logs/duolingo_full_scrape.log 2>&1 &
```

**Next Steps**:
- ETL pipeline to merge all 4 datasets (TOEFL + IELTS + Duolingo + PTE)
- Fuzzy matching for deduplication
- Populate unified database schema

---

### IELTS Accepting Organizations (October 2025) ✅

**Achievement**: Successfully scraped 12,608 unique IELTS-accepting organizations from official website

**Technical Implementation**:
- **Tool**: Playwright-based pagination scraper (Python)
- **Location**: scripts/ielts_scrape_who_accepts.py
- **Pagination**: 1,577 pages scraped (8 organization cards per page)
- **Success Rate**: 100% (all pages successfully scraped)

**Deliverables**:
1. **outputs/ielts_orgs_canonical.csv** (canonical deduplicated file)
   - 12,608 unique organization records
   - Fields: organisation_name, organisation_type, location_text, first_seen_at, crawl_run_id
   - Global coverage across 100+ countries

2. **outputs/mappings/ielts_orgs_raw.jsonl** (raw scrape data)
   - Complete scrape history with page tracking
   - Preserves all metadata for audit trail

3. **outputs/mappings/ielts_orgs_raw.csv** (raw scrape data in CSV format)
   - Same data as JSONL for easier analysis

**Key Features**:
- Pagination handling (1,577 pages via page parameter)
- Organization type classification (Education, Employer, Government)
- Comprehensive location parsing (city, state, country)
- Retry logic (3 attempts per page with 5-second backoff)
- Rate limiting (2-4 second delays between pages)
- JSONL and CSV dual output formats
- Deduplication by (name, type, location) tuple

**CSS Selectors**:
- Container: `.organisation-card`
- Name: `.organisation-card__title`
- Type: `.organisation-card__organisation-type`
- Location components: `.organisation-card__address-wrapper-city`, `__state`, `__country`

**Data Quality**:
- 100% page coverage (all 1,577 pages scraped)
- 12,608 unique organizations after deduplication
- Zero errors during full scrape
- Proper handling of multi-part locations (city, state, country)

**Scraper Execution**:
```bash
# Pilot mode (first 3 pages)
python3 scripts/ielts_scrape_who_accepts.py --pilot --pages 3

# Full scrape (all 1,577 pages)
python3 scripts/ielts_scrape_who_accepts.py --full
```

---

### PTE Academic Accepting Institutions (October 2025) ✅

**Achievement**: Successfully collected 3,894 PTE Academic-accepting institutions

**Technical Implementation**:
- **Records**: 3,894 organizations
- **Global Coverage**: Australia (AUS), United Kingdom (GBR), United States (USA), Canada (CAN), Finland (FIN), New Zealand (NZL), and more

**Deliverables**:
1. **outputs/pte_organizations.csv**
   - 3,894 institution records
   - Fields: name, type, location
   - Global distribution across multiple countries

**Data Quality**:
- 3,894 unique institutions
- Organization type: Primarily education institutions
- Location format: "City, Country Code"

**Next Steps**:
- ETL pipeline to merge all 4 datasets (TOEFL + IELTS + Duolingo + PTE = 35,269 raw records)
- Fuzzy matching for cross-dataset deduplication
- Populate unified database schema

---

## Notes

- Update this document daily during development
- Mark tasks complete immediately after finishing
- Add new tasks as discovered
- Review with team daily
- Prioritize blockers

---

*Owner: Project Manager*
*Last Review: October 7, 2025*
*Next Review: Tomorrow*
*Last Milestone: TOEFL Data Collection Complete (14,749 records)*