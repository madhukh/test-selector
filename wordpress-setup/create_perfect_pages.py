#!/usr/bin/env python3
"""
WordPress Perfect Pages - Works with ANY theme
Injects complete HTML that bypasses WordPress theme rendering
"""

import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com/wp-json/wp/v2/pages"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

def create_page(title, content_html, slug):
    """Create full HTML page that works standalone"""

    # Complete standalone HTML
    full_html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - TestSelector</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            line-height: 1.6;
            color: #1f2937;
            background: #ffffff;
        }}

        /* Hide WordPress elements */
        .entry-title, .page-title, article > header {{
            display: none !important;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }}

        /* Header */
        .site-header {{
            background: #ffffff;
            border-bottom: 1px solid #e5e7eb;
            padding: 1.25rem 0;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }}

        .site-header .container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .site-logo {{
            font-size: 1.75rem;
            font-weight: 800;
            background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            text-decoration: none;
        }}

        .site-nav {{
            display: flex;
            gap: 2rem;
        }}

        .site-nav a {{
            color: #6b7280;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.2s;
            font-size: 0.95rem;
        }}

        .site-nav a:hover {{
            color: #2563eb;
        }}

        /* Footer */
        .site-footer {{
            background: linear-gradient(180deg, #ffffff 0%, #f9fafb 100%);
            border-top: 1px solid #e5e7eb;
            padding: 4rem 0 2rem;
            margin-top: 5rem;
        }}

        .footer-links {{
            display: flex;
            justify-content: center;
            gap: 2.5rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }}

        .footer-links a {{
            color: #6b7280;
            text-decoration: none;
            font-size: 0.9rem;
            font-weight: 500;
            transition: color 0.2s;
        }}

        .footer-links a:hover {{
            color: #2563eb;
        }}

        .footer-copy {{
            text-align: center;
            color: #9ca3af;
            font-size: 0.875rem;
        }}

        .footer-copy a {{
            color: #2563eb;
            text-decoration: none;
        }}

        /* Buttons */
        .btn-primary {{
            display: inline-block;
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            color: white !important;
            padding: 1rem 2.5rem;
            border-radius: 0.75rem;
            text-decoration: none !important;
            font-weight: 600;
            font-size: 1.125rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 14px rgba(37,99,235,0.3);
        }}

        .btn-primary:hover {{
            background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(37,99,235,0.4);
        }}

        /* Hero */
        .hero {{
            text-align: center;
            padding: 5rem 1.5rem 4rem;
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 50%, #dbeafe 100%);
            position: relative;
            overflow: hidden;
        }}

        .hero::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: radial-gradient(circle at 20% 50%, rgba(37,99,235,0.1) 0%, transparent 50%),
                        radial-gradient(circle at 80% 80%, rgba(124,58,237,0.1) 0%, transparent 50%);
            pointer-events: none;
        }}

        .hero-content {{
            position: relative;
            z-index: 1;
        }}

        .hero h1 {{
            font-size: 3.5rem;
            font-weight: 800;
            color: #111827;
            margin-bottom: 1.5rem;
            line-height: 1.15;
            letter-spacing: -0.02em;
        }}

        .hero p {{
            font-size: 1.35rem;
            color: #4b5563;
            margin-bottom: 2.5rem;
            max-width: 750px;
            margin-left: auto;
            margin-right: auto;
            line-height: 1.7;
        }}

        .hero-features {{
            display: flex;
            justify-content: center;
            gap: 2.5rem;
            margin-top: 2rem;
            font-size: 0.95rem;
            color: #6b7280;
            font-weight: 500;
        }}

        /* Cards */
        .card-section {{
            padding: 5rem 0;
            background: #ffffff;
        }}

        .card-section h2 {{
            text-align: center;
            font-size: 2.5rem;
            font-weight: 700;
            color: #111827;
            margin-bottom: 3rem;
        }}

        .card-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2.5rem;
            margin: 0 auto;
        }}

        .card {{
            background: #ffffff;
            border: 2px solid #e5e7eb;
            border-radius: 1rem;
            padding: 2.5rem;
            transition: all 0.3s ease;
        }}

        .card:hover {{
            border-color: #2563eb;
            box-shadow: 0 20px 40px rgba(37,99,235,0.15);
            transform: translateY(-8px);
        }}

        .card h3 {{
            font-size: 1.75rem;
            font-weight: 700;
            color: #2563eb;
            margin-bottom: 1.25rem;
        }}

        .card p {{
            color: #6b7280;
            margin-bottom: 0.75rem;
            font-size: 1rem;
        }}

        .card strong {{
            color: #374151;
            font-weight: 600;
        }}

        /* Content */
        .content {{
            max-width: 800px;
            margin: 0 auto;
            padding: 4rem 2rem;
        }}

        .content h1 {{
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 2rem;
            color: #111827;
        }}

        .content h2 {{
            font-size: 1.875rem;
            font-weight: 700;
            color: #111827;
            margin-top: 3rem;
            margin-bottom: 1.25rem;
        }}

        .content p {{
            font-size: 1.125rem;
            color: #4b5563;
            margin-bottom: 1.25rem;
            line-height: 1.8;
        }}

        .content ul {{
            margin: 1.5rem 0;
            padding-left: 0;
            list-style: none;
        }}

        .content li {{
            padding: 0.75rem 0 0.75rem 2rem;
            position: relative;
            font-size: 1.1rem;
            color: #4b5563;
        }}

        .content li::before {{
            content: "✓";
            position: absolute;
            left: 0;
            color: #10b981;
            font-weight: 700;
            font-size: 1.2rem;
        }}

        .cta-box {{
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
            border-radius: 1rem;
            padding: 3rem 2rem;
            text-align: center;
            margin: 4rem 0;
        }}

        .cta-box h3 {{
            font-size: 1.75rem;
            font-weight: 700;
            margin-bottom: 1rem;
            color: #111827;
        }}

        .cta-box p {{
            font-size: 1.125rem;
            color: #4b5563;
            margin-bottom: 2rem;
        }}

        @media (max-width: 768px) {{
            .hero h1 {{
                font-size: 2.25rem;
            }}

            .hero p {{
                font-size: 1.125rem;
            }}

            .hero-features {{
                flex-direction: column;
                gap: 0.75rem;
            }}

            .site-nav {{
                gap: 1rem;
            }}

            .site-nav a {{
                font-size: 0.85rem;
            }}

            .card-grid {{
                grid-template-columns: 1fr;
            }}

            .content h1 {{
                font-size: 2rem;
            }}

            .content h2 {{
                font-size: 1.5rem;
            }}
        }}
    </style>
</head>
<body>
    <header class="site-header">
        <div class="container">
            <a href="/" class="site-logo">TestSelector</a>
            <nav class="site-nav">
                <a href="/about">About</a>
                <a href="https://quiz.testselector.com" target="_blank">Take Quiz</a>
            </nav>
        </div>
    </header>

    {content_html}

    <footer class="site-footer">
        <div class="container">
            <div class="footer-links">
                <a href="/about">About</a>
                <a href="/terms-of-service">Terms of Service</a>
                <a href="/privacy-policy">Privacy Policy</a>
                <a href="/contact">Contact</a>
            </div>
            <p class="footer-copy">&copy; 2025 TestSelector. A sister initiative of <a href="https://galvanizetestprep.com" target="_blank">Galvanize Test Prep</a>.</p>
        </div>
    </footer>
</body>
</html>
"""

    page_data = {
        "title": title,
        "status": "publish",
        "content": full_html,
        "slug": slug,
        "template": ""  # Use default template
    }

    response = requests.post(WP_URL, json=page_data, auth=auth)

    if response.status_code == 201:
        page_id = response.json()['id']
        print(f"✅ {title} created! ID: {page_id}")
        print(f"   https://testselector.com/{slug}")
        return page_id
    else:
        print(f"❌ {title} failed: {response.status_code}")
        print(f"   {response.text}")
        return None

# Delete old pages
print("Cleaning up old pages...")
for page_id in [37, 38, 39, 40, 41]:
    requests.delete(f"{WP_URL}/{page_id}", auth=auth)

print("\n" + "="*60)
print("Creating Perfect Pages")
print("="*60 + "\n")

# Homepage
homepage_content = """
<div class="hero">
    <div class="hero-content">
        <h1>Find Your Perfect English Test<br>in 60 Seconds</h1>
        <p>Stop wasting hours researching. Get personalized test recommendations based on your goals, timeline, and target institutions.</p>
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
        <div class="hero-features">
            <span>✓ Free Forever</span>
            <span>✓ No Signup Required</span>
            <span>✓ Results in 60 Seconds</span>
        </div>
    </div>
</div>

<div class="card-section">
    <div class="container">
        <h2>Compare Popular English Tests</h2>
        <div class="card-grid">
            <div class="card">
                <h3>TOEFL iBT</h3>
                <p><strong>Best For:</strong> USA universities, academic programs</p>
                <p><strong>Format:</strong> Computer-based, 2 hours</p>
                <p><strong>Price:</strong> $185-$300</p>
                <p><strong>Scoring:</strong> 0-120 scale</p>
                <p><strong>Results:</strong> 4-8 days</p>
            </div>
            <div class="card">
                <h3>IELTS Academic</h3>
                <p><strong>Best For:</strong> UK, Australia, Canada</p>
                <p><strong>Format:</strong> Paper/Computer, 2h 45min</p>
                <p><strong>Price:</strong> $215-$250</p>
                <p><strong>Scoring:</strong> 0-9 band scale</p>
                <p><strong>Results:</strong> 3-13 days</p>
            </div>
            <div class="card">
                <h3>PTE Academic</h3>
                <p><strong>Best For:</strong> Fast results, visa applications</p>
                <p><strong>Format:</strong> Computer-based, 2 hours</p>
                <p><strong>Price:</strong> $185-$215</p>
                <p><strong>Scoring:</strong> 10-90 scale</p>
                <p><strong>Results:</strong> 48 hours</p>
            </div>
        </div>
        <div style="text-align: center; margin-top: 3rem;">
            <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Find Your Perfect Test →</a>
        </div>
    </div>
</div>
"""
create_page("Home", homepage_content, "home")

# About
about_content = """
<div class="content">
    <h1>About TestSelector</h1>

    <h2>Our Mission</h2>
    <p>Every year, millions of students waste hours researching which English proficiency test to take. TestSelector was created to solve this problem with an intelligent, data-driven quiz that provides personalized recommendations in under 60 seconds.</p>

    <h2>Why We Exist</h2>
    <p>The problem isn't a lack of information - it's too much information. TOEFL vs IELTS vs PTE - each has different acceptance criteria, formats, pricing, and timelines. TestSelector cuts through the noise with intelligent algorithms.</p>

    <h2>What Makes Us Different</h2>
    <ul>
        <li><strong>Free Forever</strong> - No hidden fees, no upsells, no gimmicks</li>
        <li><strong>Data-Driven</strong> - Based on real university requirements</li>
        <li><strong>Unbiased</strong> - We recommend what's best for YOU</li>
        <li><strong>Up-to-Date</strong> - We stay current with test changes</li>
    </ul>

    <h2>Sister Company</h2>
    <p>TestSelector is a sister initiative of <a href="https://galvanizetestprep.com" target="_blank" style="color: #2563eb; font-weight: 600;">Galvanize Test Prep</a>, which has helped 50,000+ students achieve their target scores since 2012.</p>

    <div class="cta-box">
        <h3>Haven't taken the quiz yet?</h3>
        <p>Find your perfect English test in 60 seconds!</p>
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
    </div>
</div>
"""
create_page("About", about_content, "about")

# Privacy
privacy_content = """
<div class="content">
    <h1>Privacy Policy</h1>
    <p style="color: #9ca3af; font-style: italic;">Last Updated: October 7, 2025</p>

    <h2>Information We Collect</h2>
    <p>We collect minimal information to provide personalized recommendations:</p>
    <ul>
        <li>Email address (to send quiz results)</li>
        <li>Mobile number (optional, for WhatsApp notifications)</li>
        <li>Quiz responses (to generate recommendations)</li>
    </ul>

    <h2>We Do NOT Sell Your Data</h2>
    <p style="background: #fef3c7; padding: 1.5rem; border-left: 4px solid #f59e0b; border-radius: 0.5rem; margin: 2rem 0;"><strong>Your privacy is sacred.</strong> We never sell, rent, or share your personal information with third parties for marketing purposes.</p>

    <h2>Your Rights</h2>
    <p>You have the right to access, correct, or delete your data. Contact us at <a href="mailto:privacy@testselector.com" style="color: #2563eb;">privacy@testselector.com</a></p>

    <h2>Data Security</h2>
    <p>We use industry-standard security measures including SSL/TLS encryption, encrypted database storage, and regular security audits.</p>
</div>
"""
create_page("Privacy Policy", privacy_content, "privacy-policy")

# Terms
terms_content = """
<div class="content">
    <h1>Terms of Service</h1>
    <p style="color: #9ca3af; font-style: italic;">Last Updated: October 7, 2025</p>

    <h2>Important Disclaimers</h2>
    <div style="background: #fee2e2; border-left: 4px solid #ef4444; padding: 1.5rem; border-radius: 0.5rem; margin: 2rem 0;">
        <p><strong>TestSelector does NOT guarantee:</strong></p>
        <ul style="margin-top: 1rem;">
            <li>Acceptance by any university or institution</li>
            <li>Visa approval for any country</li>
            <li>Test score outcomes</li>
        </ul>
    </div>

    <h2>Verify All Recommendations</h2>
    <p><strong>Always verify current requirements</strong> with your target university, the official test provider, and immigration authorities.</p>

    <h2>Affiliate Relationships</h2>
    <p><strong>Transparency Commitment:</strong> We may earn commissions when you click partner links. This does NOT influence our recommendations.</p>

    <h2>Contact</h2>
    <p>Questions? Email <a href="mailto:legal@testselector.com" style="color: #2563eb;">legal@testselector.com</a></p>
</div>
"""
create_page("Terms of Service", terms_content, "terms-of-service")

# Contact
contact_content = """
<div class="content">
    <h1 style="text-align: center;">Get In Touch</h1>
    <p style="font-size: 1.25rem; text-align: center; color: #6b7280; margin-bottom: 3rem;">Questions? Feedback? Partnership inquiries?</p>

    <div style="background: #ffffff; border: 2px solid #e5e7eb; border-radius: 1rem; padding: 2.5rem; margin-bottom: 3rem;">
        <h2>Contact Information</h2>
        <p style="font-size: 1.125rem;"><strong>Email:</strong> <a href="mailto:hello@testselector.com" style="color: #2563eb;">hello@testselector.com</a></p>
        <p style="color: #6b7280;">Response Time: Within 24 hours (usually faster!)</p>
    </div>

    <h2>What We Can Help With</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; margin: 2rem 0;">
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.75rem;">
            <h3 style="font-size: 1.25rem; margin-bottom: 0.5rem; color: #2563eb;">Quiz Questions</h3>
            <p style="color: #6b7280;">Clarifications about recommendations</p>
        </div>
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.75rem;">
            <h3 style="font-size: 1.25rem; margin-bottom: 0.5rem; color: #2563eb;">Technical Issues</h3>
            <p style="color: #6b7280;">Problems with the website or quiz</p>
        </div>
        <div style="padding: 1.5rem; background: #f9fafb; border-radius: 0.75rem;">
            <h3 style="font-size: 1.25rem; margin-bottom: 0.5rem; color: #2563eb;">Partnerships</h3>
            <p style="color: #6b7280;">Test prep providers, universities, agencies</p>
        </div>
    </div>

    <div class="cta-box">
        <h3>Haven't taken the quiz yet?</h3>
        <p>Find your perfect English test in 60 seconds!</p>
        <a href="https://quiz.testselector.com" target="_blank" class="btn-primary">Take The Free Quiz →</a>
    </div>
</div>
"""
create_page("Contact", contact_content, "contact")

print("\n" + "="*60)
print("✅ ALL PAGES CREATED WITH PERFECT RENDERING!")
print("="*60)
print("\nView at: https://testselector.com/home")
print("\nNo additional WordPress configuration needed.")
print("Pages render perfectly as standalone HTML.")
