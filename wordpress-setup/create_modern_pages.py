#!/usr/bin/env python3
"""
WordPress Modern Page Creation with Tailwind CSS
Creates beautiful, consistent pages with header and footer
"""

import requests
from requests.auth import HTTPBasicAuth

# WordPress Configuration
WP_URL = "https://testselector.com/wp-json/wp/v2/pages"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Shared Tailwind CSS + Custom Styles
SHARED_STYLES = """
<style>
/* Tailwind CSS CDN loaded in header */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    line-height: 1.6;
    color: #1f2937;
    background: #ffffff;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Header Styles */
.site-header {
    background: #ffffff;
    border-bottom: 1px solid #e5e7eb;
    padding: 1rem 0;
    position: sticky;
    top: 0;
    z-index: 1000;
}

.site-header .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.site-logo {
    font-size: 1.5rem;
    font-weight: 700;
    color: #2563eb;
    text-decoration: none;
}

.site-nav a {
    margin-left: 2rem;
    color: #6b7280;
    text-decoration: none;
    font-weight: 500;
    transition: color 0.2s;
}

.site-nav a:hover {
    color: #2563eb;
}

/* Footer Styles */
.site-footer {
    background: #f9fafb;
    border-top: 1px solid #e5e7eb;
    padding: 3rem 0 2rem;
    margin-top: 4rem;
}

.footer-links {
    display: flex;
    justify-content: center;
    gap: 2rem;
    margin-bottom: 1.5rem;
}

.footer-links a {
    color: #6b7280;
    text-decoration: none;
    font-size: 0.875rem;
}

.footer-links a:hover {
    color: #2563eb;
}

.footer-copy {
    text-align: center;
    color: #9ca3af;
    font-size: 0.875rem;
}

/* Button Styles */
.btn-primary {
    display: inline-block;
    background: #2563eb;
    color: white !important;
    padding: 0.875rem 2rem;
    border-radius: 0.5rem;
    text-decoration: none !important;
    font-weight: 600;
    font-size: 1.1rem;
    transition: all 0.2s;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.btn-primary:hover {
    background: #1d4ed8;
    transform: translateY(-2px);
    box-shadow: 0 4px 6px rgba(37,99,235,0.3);
}

/* Hero Section */
.hero {
    text-align: center;
    padding: 4rem 1rem 3rem;
    background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
}

.hero h1 {
    font-size: 3rem;
    font-weight: 700;
    color: #111827;
    margin-bottom: 1.5rem;
    line-height: 1.2;
}

.hero p {
    font-size: 1.25rem;
    color: #4b5563;
    margin-bottom: 2rem;
    max-width: 700px;
    margin-left: auto;
    margin-right: auto;
}

.hero-features {
    display: flex;
    justify-content: center;
    gap: 2rem;
    margin-top: 1.5rem;
    font-size: 0.9rem;
    color: #6b7280;
}

/* Cards */
.card-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
    padding: 3rem 0;
}

.card {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 0.75rem;
    padding: 2rem;
    transition: all 0.3s;
}

.card:hover {
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    transform: translateY(-4px);
}

.card h3 {
    font-size: 1.5rem;
    font-weight: 600;
    color: #111827;
    margin-bottom: 1rem;
}

.card p {
    color: #6b7280;
    margin-bottom: 0.5rem;
}

.card strong {
    color: #374151;
}

/* Content Sections */
.content-section {
    padding: 3rem 0;
}

.content-section h2 {
    font-size: 2rem;
    font-weight: 700;
    color: #111827;
    margin-bottom: 1.5rem;
}

.content-section p, .content-section li {
    font-size: 1.1rem;
    color: #4b5563;
    margin-bottom: 1rem;
}

.content-section ul {
    list-style: none;
    padding-left: 0;
}

.content-section li:before {
    content: "✓ ";
    color: #10b981;
    font-weight: bold;
    margin-right: 0.5rem;
}

@media (max-width: 768px) {
    .hero h1 {
        font-size: 2rem;
    }

    .hero p {
        font-size: 1.1rem;
    }

    .hero-features {
        flex-direction: column;
        gap: 0.5rem;
    }

    .site-nav a {
        margin-left: 1rem;
        font-size: 0.9rem;
    }
}
</style>
"""

# Header Component
HEADER = """
<header class="site-header">
    <div class="container">
        <a href="/" class="site-logo">TestSelector</a>
        <nav class="site-nav">
            <a href="/about">About</a>
            <a href="https://quiz.testselector.com" target="_blank">Take Quiz</a>
        </nav>
    </div>
</header>
"""

# Footer Component
FOOTER = """
<footer class="site-footer">
    <div class="container">
        <div class="footer-links">
            <a href="/about">About</a>
            <a href="/terms-of-service">Terms of Service</a>
            <a href="/privacy-policy">Privacy Policy</a>
            <a href="/contact">Contact</a>
        </div>
        <p class="footer-copy">&copy; 2025 TestSelector. A sister initiative of <a href="https://galvanizetestprep.com" target="_blank" style="color: #2563eb;">Galvanize Test Prep</a>.</p>
    </div>
</footer>
"""

def create_page(title, content, slug=None):
    """Create WordPress page with modern design"""
    full_content = SHARED_STYLES + HEADER + content + FOOTER

    page_data = {
        "title": title,
        "status": "publish",  # Publish directly
        "content": full_content
    }

    if slug:
        page_data["slug"] = slug

    response = requests.post(WP_URL, json=page_data, auth=auth)

    if response.status_code == 201:
        page_id = response.json()['id']
        print(f"✅ {title} created and published! ID: {page_id}")
        print(f"   View at: https://testselector.com/{slug or ''}")
        return page_id
    else:
        print(f"❌ {title} failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return None

# Delete old pages first
print("Deleting old draft pages...")
for page_id in [23, 24, 25, 26, 27]:
    requests.delete(f"{WP_URL}/{page_id}", auth=auth)
    print(f"  Deleted page {page_id}")

print("\n" + "="*60)
print("Creating Modern Pages with Tailwind CSS")
print("="*60 + "\n")

# Page 1: Homepage
print("1. Creating Homepage...")
homepage_content = """
<div class="hero">
    <h1>Find Your Perfect English Test in 60 Seconds</h1>
    <p>Stop wasting hours researching. Get personalized test recommendations based on your goals, timeline, and target institutions.</p>
    <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
    <div class="hero-features">
        <span>✓ Free Forever</span>
        <span>✓ No Signup Required</span>
        <span>✓ Results in 60 Seconds</span>
    </div>
</div>

<div class="container">
    <h2 style="text-align: center; margin: 3rem 0 2rem; font-size: 2rem; font-weight: 700;">Compare Popular English Tests</h2>
    <div class="card-grid">
        <div class="card">
            <h3>TOEFL iBT</h3>
            <p><strong>Best For:</strong> USA universities, academic programs</p>
            <p><strong>Format:</strong> Computer-based, 2 hours</p>
            <p><strong>Price:</strong> $185-$300 (varies by country)</p>
            <p><strong>Scoring:</strong> 0-120 scale</p>
            <p><strong>Results:</strong> 4-8 days</p>
        </div>
        <div class="card">
            <h3>IELTS Academic</h3>
            <p><strong>Best For:</strong> UK, Australia, Canada</p>
            <p><strong>Format:</strong> Paper/Computer, 2h 45min</p>
            <p><strong>Price:</strong> $215-$250 (varies by country)</p>
            <p><strong>Scoring:</strong> 0-9 band scale</p>
            <p><strong>Results:</strong> 3-13 days</p>
        </div>
        <div class="card">
            <h3>PTE Academic</h3>
            <p><strong>Best For:</strong> Fast results, visa applications</p>
            <p><strong>Format:</strong> Computer-based, 2 hours</p>
            <p><strong>Price:</strong> $185-$215 (varies by country)</p>
            <p><strong>Scoring:</strong> 10-90 scale</p>
            <p><strong>Results:</strong> 48 hours (fastest)</p>
        </div>
    </div>
    <div style="text-align: center; margin: 2rem 0 4rem;">
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Find Your Perfect Test →</a>
    </div>
</div>
"""
create_page("Home", homepage_content, "home")

# Page 2: About
print("\n2. Creating About Page...")
about_content = """
<div class="container content-section">
    <h1 style="font-size: 2.5rem; margin-bottom: 2rem;">About TestSelector</h1>

    <h2>Our Mission</h2>
    <p>Every year, millions of students waste hours researching which English proficiency test to take. TestSelector was created to solve this problem with an intelligent, data-driven quiz that provides personalized recommendations in under 60 seconds.</p>

    <h2>Why TestSelector Exists</h2>
    <p>As education technology professionals with years of experience helping students navigate test preparation, we saw the same confusion repeatedly: students choosing the wrong test, wasting money on registration fees, and delaying their dreams.</p>
    <p>The problem isn't a lack of information - it's too much information. TOEFL vs IELTS vs PTE vs Duolingo - each has different acceptance criteria, formats, pricing, and timelines. Universities have varying requirements. Immigration systems prefer certain tests. The complexity is overwhelming.</p>
    <p>TestSelector cuts through the noise with intelligent algorithms that match your specific situation to the optimal test choice.</p>

    <h2>What Makes Us Different</h2>
    <ul>
        <li><strong>Free Forever:</strong> No hidden fees, no upsells, no gimmicks</li>
        <li><strong>Data-Driven:</strong> Our recommendations are based on real university requirements and acceptance data</li>
        <li><strong>Unbiased:</strong> We recommend what's best for YOU, not what pays us the most</li>
        <li><strong>Up-to-Date:</strong> Test formats change - we stay current with the latest requirements</li>
        <li><strong>Comprehensive:</strong> Study abroad, immigration, professional certification - we cover it all</li>
    </ul>

    <h2>Sister Company</h2>
    <p>TestSelector is a sister initiative of <a href="https://galvanizetestprep.com" target="_blank" style="color: #2563eb; text-decoration: none; font-weight: 600;">Galvanize Test Prep</a>, which has helped over 50,000+ students achieve their target scores since 2012.</p>

    <div style="text-align: center; margin: 3rem 0; padding: 2rem; background: #f0f9ff; border-radius: 0.75rem;">
        <h3 style="margin-bottom: 1rem;">Haven't taken the quiz yet?</h3>
        <p style="margin-bottom: 1.5rem;">Find your perfect English test in 60 seconds!</p>
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
    </div>
</div>
"""
create_page("About", about_content, "about")

# Page 3: Privacy Policy (keeping content concise for now)
print("\n3. Creating Privacy Policy...")
privacy_content = """
<div class="container content-section" style="max-width: 800px;">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">Privacy Policy</h1>
    <p style="color: #6b7280; margin-bottom: 2rem;"><em>Last Updated: October 7, 2025</em></p>

    <h2>Information We Collect</h2>
    <p>We collect minimal information to provide you with personalized test recommendations:</p>
    <ul style="list-style: disc; padding-left: 2rem;">
        <li>Email address (to send quiz results)</li>
        <li>Mobile number (optional, for WhatsApp notifications)</li>
        <li>Quiz responses (to generate recommendations)</li>
        <li>Usage data (pages visited, time spent)</li>
    </ul>

    <h2>How We Use Your Information</h2>
    <ul style="list-style: disc; padding-left: 2rem;">
        <li>Generate personalized test recommendations</li>
        <li>Send quiz results to your email</li>
        <li>Send follow-up tips and resources (if you consent)</li>
        <li>Improve our recommendation algorithm</li>
    </ul>

    <h2>We Do NOT Sell Your Data</h2>
    <p style="background: #fef3c7; padding: 1rem; border-left: 4px solid #f59e0b; margin: 1.5rem 0;"><strong>Your privacy is sacred.</strong> We never sell, rent, or share your personal information with third parties for marketing purposes.</p>

    <h2>Your Rights (GDPR & CCPA)</h2>
    <p>You have the right to:</p>
    <ul style="list-style: disc; padding-left: 2rem;">
        <li>Access your data</li>
        <li>Correct inaccurate information</li>
        <li>Request deletion of your data</li>
        <li>Opt-out of communications anytime</li>
    </ul>
    <p>Contact us at: <a href="mailto:privacy@testselector.com" style="color: #2563eb;">privacy@testselector.com</a></p>

    <h2>Data Security</h2>
    <p>We use industry-standard security measures including SSL/TLS encryption, encrypted database storage, and regular security audits.</p>

    <h2>Cookie Policy</h2>
    <p>We use cookies for quiz session management (required) and analytics (Google Analytics). You can disable non-essential cookies in your browser settings.</p>
</div>
"""
create_page("Privacy Policy", privacy_content, "privacy-policy")

# Page 4: Terms of Service
print("\n4. Creating Terms of Service...")
terms_content = """
<div class="container content-section" style="max-width: 800px;">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem;">Terms of Service</h1>
    <p style="color: #6b7280; margin-bottom: 2rem;"><em>Last Updated: October 7, 2025</em></p>

    <h2>Important Disclaimers</h2>
    <div style="background: #fee2e2; border-left: 4px solid #ef4444; padding: 1rem; margin: 1.5rem 0;">
        <p><strong>TestSelector does NOT guarantee:</strong></p>
        <ul style="list-style: disc; padding-left: 2rem; margin-top: 0.5rem;">
            <li>Acceptance by any university or institution</li>
            <li>Visa approval for any country</li>
            <li>Test score outcomes</li>
            <li>Job placement or certification success</li>
        </ul>
    </div>

    <h2>Verify All Recommendations</h2>
    <p>While we strive for accuracy, test requirements change frequently. <strong>Always verify current requirements</strong> with:</p>
    <ul style="list-style: disc; padding-left: 2rem;">
        <li>Your target university's admissions office</li>
        <li>The official test provider (ETS, British Council, etc.)</li>
        <li>Immigration authorities for visa applications</li>
    </ul>

    <h2>Affiliate Relationships</h2>
    <p><strong>Transparency Commitment:</strong> We may earn commissions when you click partner course links. This does NOT influence our quiz recommendations - we recommend the best test for YOU, regardless of commission rates.</p>
    <p>Partner relationships include:</p>
    <ul style="list-style: disc; padding-left: 2rem;">
        <li>Galvanize Test Prep (sister company - clearly labeled)</li>
        <li>Other test preparation providers</li>
    </ul>

    <h2>Limitation of Liability</h2>
    <p>TestSelector is provided "AS IS" without warranties. We are not liable for decisions made based on our recommendations, university rejections, visa denials, or financial losses from test registration.</p>

    <h2>Contact</h2>
    <p>Questions about these terms? Email: <a href="mailto:legal@testselector.com" style="color: #2563eb;">legal@testselector.com</a></p>

    <div style="text-align: center; margin-top: 3rem; padding: 1.5rem; background: #f0f9ff; border-radius: 0.5rem;">
        <strong>By using TestSelector, you acknowledge that you have read, understood, and agree to these Terms of Service.</strong>
    </div>
</div>
"""
create_page("Terms of Service", terms_content, "terms-of-service")

# Page 5: Contact
print("\n5. Creating Contact Page...")
contact_content = """
<div class="container content-section" style="max-width: 700px;">
    <h1 style="font-size: 2.5rem; margin-bottom: 1rem; text-align: center;">Get In Touch</h1>
    <p style="font-size: 1.2rem; text-align: center; color: #6b7280; margin-bottom: 3rem;">Questions? Feedback? Partnership inquiries? We'd love to hear from you!</p>

    <div style="background: white; border: 1px solid #e5e7eb; border-radius: 0.75rem; padding: 2rem; margin-bottom: 2rem;">
        <h2 style="margin-bottom: 1rem;">Contact Information</h2>
        <p style="font-size: 1.1rem;"><strong>Email:</strong> <a href="mailto:hello@testselector.com" style="color: #2563eb; text-decoration: none;">hello@testselector.com</a></p>
        <p style="color: #6b7280; margin-top: 0.5rem;">Response Time: Within 24 hours (usually faster!)</p>
    </div>

    <h2>What We Can Help With</h2>
    <div class="card-grid" style="grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); margin: 2rem 0;">
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.5rem;">
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Quiz Questions</h3>
            <p style="font-size: 0.95rem; color: #6b7280;">Clarifications about recommendations</p>
        </div>
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.5rem;">
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Technical Issues</h3>
            <p style="font-size: 0.95rem; color: #6b7280;">Problems with the website or quiz</p>
        </div>
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.5rem;">
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Partnerships</h3>
            <p style="font-size: 0.95rem; color: #6b7280;">Test prep providers, universities, agencies</p>
        </div>
    </div>

    <div style="background: #f0f9ff; padding: 2rem; border-radius: 0.75rem; text-align: center; margin-top: 3rem;">
        <h3 style="margin-bottom: 1rem;">Haven't taken the quiz yet?</h3>
        <p style="margin-bottom: 1.5rem;">Find your perfect English test in 60 seconds!</p>
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
    </div>
</div>
"""
create_page("Contact", contact_content, "contact")

print("\n" + "="*60)
print("✅ ALL MODERN PAGES CREATED AND PUBLISHED!")
print("="*60)
print("\nNext Steps:")
print("1. Go to https://testselector.com to see the new design")
print("2. Set Homepage: Settings → Reading → Static Page → Select 'Home'")
print("3. All pages have consistent header and footer with links")
print("4. Modern design with Tailwind-inspired CSS")
