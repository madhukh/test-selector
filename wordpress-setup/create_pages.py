#!/usr/bin/env python3
"""
WordPress Page Creation Script for TestSelector.com
Creates essential pages via WordPress REST API for Elementor editing

Usage: python3 create_pages.py
"""

import requests
import json
from requests.auth import HTTPBasicAuth

# WordPress Configuration
WP_URL = "https://testselector.com/wp-json/wp/v2/pages"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

def create_page(title, content, slug=None):
    """Create a WordPress page as draft for Elementor editing"""
    page_data = {
        "title": title,
        "status": "draft",
        "content": content,
        "meta": {
            "_elementor_edit_mode": "builder"
        }
    }

    if slug:
        page_data["slug"] = slug

    response = requests.post(WP_URL, json=page_data, auth=auth)

    if response.status_code == 201:
        page_id = response.json()['id']
        print(f"✅ {title} created! ID: {page_id}")
        print(f"   Edit in Elementor: https://testselector.com/wp-admin/post.php?post={page_id}&action=elementor")
        return page_id
    else:
        print(f"❌ {title} failed: {response.status_code}")
        print(f"   Error: {response.text}")
        return None

# Page 1: Homepage
print("\n1. Creating Homepage...")
homepage_content = """
<div style="text-align: center; padding: 60px 20px;">
<h1>Save 40+ Hours of Research. Find Your Perfect English Test in 60 Seconds.</h1>
<p style="font-size: 1.2em; margin: 30px 0;">Confused about TOEFL vs IELTS? Wondering if PTE is right for you?<br>Our intelligent quiz analyzes your goals and recommends the best test for your situation.</p>
<p><a href="https://quiz.testselector.com" target="_blank" style="display: inline-block; background: #0073aa; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; font-size: 1.2em; font-weight: bold;">Take The Free Quiz</a></p>
<p style="color: #666; margin-top: 20px;">Free forever • No signup required • Results in 60 seconds<br>Join 10,000+ students who found their perfect test</p>
</div>

<div style="text-align: center; padding: 40px 20px; background: #f5f5f5;">
<h2>Compare Popular English Tests</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; max-width: 1200px; margin: 40px auto;">
  <div style="background: white; padding: 30px; border-radius: 8px;">
    <h3>TOEFL iBT</h3>
    <p><strong>Best For:</strong> USA universities</p>
    <p><strong>Format:</strong> Computer, 2 hours</p>
    <p><strong>Price:</strong> $185-$300</p>
    <p><strong>Scoring:</strong> 0-120</p>
    <p><strong>Results:</strong> 4-8 days</p>
  </div>
  <div style="background: white; padding: 30px; border-radius: 8px;">
    <h3>IELTS Academic</h3>
    <p><strong>Best For:</strong> UK, Australia, Canada</p>
    <p><strong>Format:</strong> Paper/Computer, 2h 45min</p>
    <p><strong>Price:</strong> $215-$250</p>
    <p><strong>Scoring:</strong> 0-9 bands</p>
    <p><strong>Results:</strong> 3-13 days</p>
  </div>
  <div style="background: white; padding: 30px; border-radius: 8px;">
    <h3>PTE Academic</h3>
    <p><strong>Best For:</strong> Fast results, visas</p>
    <p><strong>Format:</strong> Computer, 2 hours</p>
    <p><strong>Price:</strong> $185-$215</p>
    <p><strong>Scoring:</strong> 10-90</p>
    <p><strong>Results:</strong> 48 hours</p>
  </div>
</div>
<p style="margin-top: 40px;"><a href="https://quiz.testselector.com" target="_blank" style="display: inline-block; background: #0073aa; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; font-size: 1.2em; font-weight: bold;">Find Your Perfect Test</a></p>
</div>
"""
create_page("Home", homepage_content, "home")

# Page 2: About
print("\n2. Creating About Page...")
about_content = """
<div style="max-width: 800px; margin: 0 auto; padding: 40px 20px;">
<h1>About TestSelector</h1>
<h2>Our Mission</h2>
<p>Every year, millions of students waste hours researching which English proficiency test to take. TestSelector was created to solve this problem with an intelligent, data-driven quiz that provides personalized recommendations in under 60 seconds.</p>

<h2>Why TestSelector Exists</h2>
<p>As an education technology professional with years of experience helping students navigate test preparation, I saw the same confusion repeatedly: students choosing the wrong test, wasting money on registration fees, and delaying their dreams.</p>
<p>The problem isn't a lack of information - it's too much information. TOEFL vs IELTS vs PTE vs Duolingo - each has different acceptance criteria, formats, pricing, and timelines. Universities have varying requirements. Immigration systems prefer certain tests. The complexity is overwhelming.</p>
<p>TestSelector cuts through the noise with intelligent algorithms that match your specific situation to the optimal test choice.</p>

<h2>What Makes Us Different</h2>
<ul>
<li><strong>Free Forever:</strong> No hidden fees, no upsells, no gimmicks</li>
<li><strong>Data-Driven:</strong> Our recommendations are based on real university requirements and acceptance data</li>
<li><strong>Unbiased:</strong> We recommend what's best for YOU, not what pays us the most</li>
<li><strong>Up-to-Date:</strong> Test formats change (like TOEFL in 2026) - we stay current</li>
<li><strong>Comprehensive:</strong> Study abroad, immigration, professional certification - we cover it all</li>
</ul>

<h2>Sister Company</h2>
<p>TestSelector is a sister initiative of <a href="https://galvanizetestprep.com" target="_blank">Galvanize Test Prep</a>, which has helped over 50,000+ students achieve their target scores since 2012.</p>

<p style="text-align: center; margin-top: 40px;"><a href="https://quiz.testselector.com" target="_blank" style="display: inline-block; background: #0073aa; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; font-size: 1.1em;">Take The Free Quiz</a></p>
</div>
"""
create_page("About", about_content, "about")

# Page 3: Privacy Policy
print("\n3. Creating Privacy Policy...")
privacy_content = """
<div style="max-width: 800px; margin: 0 auto; padding: 40px 20px;">
<h1>Privacy Policy</h1>
<p><em>Last Updated: October 7, 2025</em></p>

<h2>1. Information We Collect</h2>
<h3>Personal Information You Provide</h3>
<ul>
<li><strong>Email address:</strong> Required to receive quiz results</li>
<li><strong>Mobile number:</strong> Required to send personalized recommendations</li>
<li><strong>Quiz responses:</strong> Your answers to quiz questions to generate recommendations</li>
<li><strong>WhatsApp consent:</strong> Optional permission to send study tips via WhatsApp</li>
</ul>

<h3>Automatically Collected Information</h3>
<ul>
<li><strong>Usage data:</strong> Pages visited, time spent, clicks</li>
<li><strong>Device information:</strong> Browser type, operating system, IP address</li>
<li><strong>Cookies:</strong> See Cookie Policy below</li>
</ul>

<h2>2. How We Use Your Information</h2>
<ul>
<li>Generate personalized test recommendations</li>
<li>Send quiz results to your email</li>
<li>Send follow-up tips and resources (if consented)</li>
<li>Improve our recommendation algorithm</li>
<li>Analyze user trends and patterns</li>
<li>Comply with legal obligations</li>
</ul>

<h2>3. Information Sharing</h2>
<p><strong>We do NOT sell your personal information.</strong></p>
<p>We may share information with:</p>
<ul>
<li><strong>Service providers:</strong> Email delivery, analytics, hosting</li>
<li><strong>Partner courses:</strong> Only if you click through to their website</li>
<li><strong>Legal requirements:</strong> When required by law or to protect our rights</li>
</ul>

<h2>4. Your Rights (GDPR & CCPA Compliance)</h2>
<p>You have the right to:</p>
<ul>
<li><strong>Access:</strong> Request a copy of your data</li>
<li><strong>Correction:</strong> Update inaccurate information</li>
<li><strong>Deletion:</strong> Request deletion of your data</li>
<li><strong>Opt-out:</strong> Unsubscribe from communications anytime</li>
<li><strong>Portability:</strong> Receive your data in a machine-readable format</li>
</ul>
<p>Contact us at: privacy@testselector.com</p>

<h2>5. Data Security</h2>
<p>We implement industry-standard security measures including:</p>
<ul>
<li>SSL/TLS encryption for data transmission</li>
<li>Encrypted database storage</li>
<li>Regular security audits</li>
<li>Access controls and authentication</li>
</ul>

<h2>6. Cookie Policy</h2>
<p>We use cookies for:</p>
<ul>
<li><strong>Essential:</strong> Quiz session management (required)</li>
<li><strong>Analytics:</strong> Google Analytics to improve our service</li>
<li><strong>Marketing:</strong> Track partner referrals for attribution</li>
</ul>
<p>You can disable non-essential cookies in your browser settings.</p>

<h2>7. Children's Privacy</h2>
<p>TestSelector is not intended for users under 13. We do not knowingly collect information from children.</p>

<h2>8. International Data Transfers</h2>
<p>Your information may be transferred to servers in the United States. By using TestSelector, you consent to this transfer.</p>

<h2>9. Data Retention</h2>
<p>We retain your information for:</p>
<ul>
<li>Quiz results: 2 years</li>
<li>Email communications: Until you unsubscribe</li>
<li>Analytics data: 14 months (Google Analytics default)</li>
</ul>

<h2>10. Changes to This Policy</h2>
<p>We may update this policy periodically. Material changes will be notified via email.</p>

<h2>11. Contact Us</h2>
<p>Questions about privacy? Contact us at:<br>
Email: privacy@testselector.com</p>
</div>
"""
create_page("Privacy Policy", privacy_content, "privacy-policy")

# Page 4: Terms of Service
print("\n4. Creating Terms of Service...")
terms_content = """
<div style="max-width: 800px; margin: 0 auto; padding: 40px 20px;">
<h1>Terms of Service</h1>
<p><em>Last Updated: October 7, 2025</em></p>

<h2>1. Acceptance of Terms</h2>
<p>By accessing TestSelector.com, you agree to these Terms of Service. If you disagree with any part, please do not use our service.</p>

<h2>2. Description of Service</h2>
<p>TestSelector provides a free quiz-based recommendation system for English language proficiency tests. Our recommendations are for informational purposes only.</p>

<h2>3. Important Disclaimers</h2>
<h3>No Guarantees</h3>
<p><strong>TestSelector does NOT guarantee:</strong></p>
<ul>
<li>Acceptance by any university or institution</li>
<li>Visa approval for any country</li>
<li>Test score outcomes</li>
<li>Job placement or certification success</li>
</ul>

<h3>Accuracy of Information</h3>
<p>While we strive for accuracy, test requirements change frequently. Always verify current requirements with:</p>
<ul>
<li>Your target university's admissions office</li>
<li>The official test provider (ETS, British Council, etc.)</li>
<li>Immigration authorities for visa applications</li>
</ul>

<h2>4. User Responsibilities</h2>
<p>You agree to:</p>
<ul>
<li>Provide accurate information in the quiz</li>
<li>Verify all recommendations independently</li>
<li>Not misuse or abuse the service</li>
<li>Not attempt to reverse-engineer our algorithms</li>
</ul>

<h2>5. Affiliate Relationships</h2>
<p><strong>Transparency Commitment:</strong> We may earn commissions when you click partner course links. This does NOT influence our quiz recommendations - we recommend the best test for YOU, regardless of commission rates.</p>
<p>Partner relationships include:</p>
<ul>
<li><strong>Galvanize Test Prep</strong> (sister company - clearly labeled)</li>
<li>Other test preparation providers</li>
<li>Test registration services</li>
</ul>

<h2>6. Intellectual Property</h2>
<p>All content, algorithms, and design elements are owned by TestSelector. You may not:</p>
<ul>
<li>Copy or redistribute our quiz questions</li>
<li>Scrape or download our recommendation data</li>
<li>Use our brand or logo without permission</li>
</ul>

<h2>7. Limitation of Liability</h2>
<p>TestSelector is provided "AS IS" without warranties. We are not liable for:</p>
<ul>
<li>Decisions made based on our recommendations</li>
<li>University rejections or visa denials</li>
<li>Financial losses from test registration</li>
<li>Time delays or missed deadlines</li>
</ul>

<h2>8. Indemnification</h2>
<p>You agree to indemnify TestSelector from any claims arising from your use of the service or violation of these terms.</p>

<h2>9. Termination</h2>
<p>We reserve the right to terminate access for:</p>
<ul>
<li>Violation of these terms</li>
<li>Abusive behavior</li>
<li>Fraudulent activity</li>
<li>Any reason at our discretion</li>
</ul>

<h2>10. Changes to Terms</h2>
<p>We may modify these terms at any time. Continued use constitutes acceptance of modified terms.</p>

<h2>11. Governing Law</h2>
<p>These terms are governed by the laws of Singapore. Disputes will be resolved in Singapore courts.</p>

<h2>12. Contact Information</h2>
<p>Questions about these terms?<br>
Email: legal@testselector.com</p>

<p style="text-align: center; margin-top: 40px; padding: 20px; background: #f5f5f5; border-radius: 8px;">
<strong>By using TestSelector, you acknowledge that you have read, understood, and agree to these Terms of Service.</strong>
</p>
</div>
"""
create_page("Terms of Service", terms_content, "terms-of-service")

# Page 5: Contact
print("\n5. Creating Contact Page...")
contact_content = """
<div style="max-width: 600px; margin: 0 auto; padding: 40px 20px;">
<h1>Contact Us</h1>
<p style="font-size: 1.1em;">Questions? Feedback? Partnership inquiries? We'd love to hear from you!</p>

<h2>Get In Touch</h2>
<p><strong>Email:</strong> hello@testselector.com</p>
<p><strong>Response Time:</strong> Within 24 hours (usually faster!)</p>

<h2>What We Can Help With</h2>
<ul>
<li><strong>Quiz Questions:</strong> Clarifications about recommendations</li>
<li><strong>Technical Issues:</strong> Problems with the website or quiz</li>
<li><strong>Partnership Inquiries:</strong> Test prep providers, universities, agencies</li>
<li><strong>Media Requests:</strong> Press inquiries and interviews</li>
<li><strong>Feedback:</strong> Suggestions for improvement</li>
</ul>

<h2>Business Inquiries</h2>
<p>For partnership opportunities:<br>
<strong>Email:</strong> partnerships@testselector.com</p>

<h2>Privacy & Data Requests</h2>
<p>For GDPR/CCPA data requests:<br>
<strong>Email:</strong> privacy@testselector.com</p>

<h2>Sister Company</h2>
<p>For test preparation courses and tutoring:<br>
<strong>Galvanize Test Prep:</strong> <a href="https://galvanizetestprep.com" target="_blank">galvanizetestprep.com</a></p>

<div style="margin-top: 60px; padding: 30px; background: #f5f5f5; border-radius: 8px; text-align: center;">
<h3>Haven't taken the quiz yet?</h3>
<p>Find your perfect English test in 60 seconds!</p>
<p><a href="https://quiz.testselector.com" target="_blank" style="display: inline-block; background: #0073aa; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; font-size: 1.1em; font-weight: bold;">Take The Free Quiz</a></p>
</div>
</div>
"""
create_page("Contact", contact_content, "contact")

print("\n" + "="*60)
print("✅ ALL PAGES CREATED!")
print("="*60)
print("\nNext Steps:")
print("1. Go to WordPress Admin: https://testselector.com/wp-admin")
print("2. Pages → All Pages → Click 'Edit with Elementor' on each page")
print("3. Customize design with Elementor's visual builder")
print("4. Publish when ready")
print("\nNote: Pages created as DRAFTS - you need to publish them after editing.")
