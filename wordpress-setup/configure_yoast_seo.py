#!/usr/bin/env python3
"""
Configure Yoast SEO metadata for all TestSelector pages
Includes: Focus keyphrase, meta title, meta description, and indexation settings
"""

import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# SEO Configuration for each page
# Format: (page_id, title, focus_keyphrase, meta_title, meta_description, index_setting)
PAGES_SEO = [
    (
        47,
        "Homepage",
        "english test selector",
        "English Test Selector: Find Your Perfect Test in 3 Minutes",
        "Find your perfect English test in 3 minutes. Get personalized TOEFL, IELTS, PTE or Duolingo recommendations based on your study destination, timeline and goals.",
        "index"  # Should be indexed
    ),
    (
        136,
        "TOEFL Guide",
        "toefl test guide",
        "Complete TOEFL Guide 2025: Format, Scoring & Requirements",
        "Complete TOEFL iBT guide 2025: test format, scoring, acceptance, prep tips. Learn if TOEFL is right for your study abroad goals in USA, Canada, UK.",
        "index"
    ),
    (
        137,
        "IELTS Guide",
        "ielts test guide",
        "Complete IELTS Guide 2025: Format, Band Scores & Acceptance",
        "Complete IELTS Academic guide 2025: test format, band scores, acceptance, preparation. Perfect for UK, Australia, Canada university applications.",
        "index"
    ),
    (
        138,
        "PTE Guide",
        "pte academic guide",
        "Complete PTE Guide 2025: AI Scoring, Format & Fast Results",
        "Complete PTE Academic guide 2025: AI scoring, 48-hour results, test format. Fast, fair English test for Australia, UK and New Zealand universities.",
        "index"
    ),
    (
        140,
        "Duolingo Guide",
        "duolingo english test guide",
        "Duolingo English Test Guide 2025: $59 At-Home Test",
        "Complete Duolingo English Test guide 2025: $59 at-home test, 1-hour duration, 48-hour results. Affordable English proficiency for study abroad.",
        "index"
    ),
    (
        168,
        "How It Works",
        "how test selector works",
        "How TestSelector Works: 3-Step English Test Match",
        "Find your perfect English test in 3 simple steps. No signup required, completely free, instant personalized recommendations for TOEFL, IELTS, PTE or Duolingo.",
        "index"
    ),
    (
        170,
        "About",
        "about test selector",
        "About TestSelector: Honest English Test Recommendations",
        "Learn about TestSelector's mission to help students find the right English test. Context-based recommendations, not generic comparisons. Transparent and student-focused.",
        "index"
    ),
    (
        172,
        "Contact",
        "contact test selector",
        "Contact TestSelector: Questions About English Tests",
        "Contact TestSelector for questions about the quiz, recommendations, partnerships or technical support. Email: hello@testselector.com",
        "index"
    ),
    (
        49,
        "Privacy Policy",
        "test selector privacy policy",
        "Privacy Policy - TestSelector.com",
        "TestSelector.com Privacy Policy: How we collect, use and protect your data. GDPR-compliant privacy practices for our English test recommendation quiz.",
        "noindex"  # Legal pages typically noindex
    ),
    (
        50,
        "Terms of Service",
        "test selector terms",
        "Terms of Service - TestSelector.com",
        "TestSelector.com Terms of Service: User responsibilities, disclaimers and legal information for our free English test recommendation service.",
        "noindex"
    ),
    (
        174,
        "By Country",
        "english tests by country",
        "English Tests by Country: Country-Specific Requirements",
        "Find country-specific English test requirements for study abroad. Explore TOEFL, IELTS, PTE and Duolingo acceptance by destination country.",
        "index"
    ),
    (
        175,
        "Comparisons",
        "english test comparisons",
        "English Test Comparisons: TOEFL vs IELTS vs PTE vs Duolingo",
        "Compare English proficiency tests side-by-side. Detailed comparisons of TOEFL, IELTS, PTE and Duolingo for study abroad applications.",
        "index"
    ),
    (
        176,
        "Blog",
        "test selector blog",
        "TestSelector Blog: English Test Tips & Study Abroad Advice",
        "Expert advice on English proficiency tests, study abroad applications, and test preparation strategies. Updated guides for TOEFL, IELTS, PTE and Duolingo.",
        "index"
    ),
    (
        177,
        "Cookie Policy",
        "test selector cookies",
        "Cookie Policy - TestSelector.com",
        "TestSelector.com Cookie Policy: How we use cookies to improve your experience and provide personalized English test recommendations.",
        "noindex"
    ),
]

def update_yoast_seo(page_id, title, keyphrase, meta_title, meta_description, index_setting):
    """Update Yoast SEO metadata for a page"""

    # Yoast SEO uses the yoast_wpseo_* meta fields
    yoast_data = {
        "yoast_head_json": {
            "title": meta_title,
            "description": meta_description,
            "robots": {
                "index": index_setting,
                "follow": "follow",
                "max-snippet": "-1",
                "max-image-preview": "large",
                "max-video-preview": "-1"
            }
        },
        "meta": {
            "_yoast_wpseo_focuskw": keyphrase,
            "_yoast_wpseo_title": meta_title,
            "_yoast_wpseo_metadesc": meta_description,
            "_yoast_wpseo_meta-robots-noindex": "0" if index_setting == "index" else "1",
            "_yoast_wpseo_meta-robots-nofollow": "0"
        }
    }

    try:
        # Update page meta fields
        response = requests.post(
            f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
            json={
                "meta": yoast_data["meta"]
            },
            auth=auth,
            timeout=30
        )

        if response.status_code == 200:
            return True
        else:
            print(f"   ❌ Error: {response.status_code}")
            print(f"   Response: {response.text[:200]}")
            return False

    except Exception as e:
        print(f"   ❌ Exception: {str(e)}")
        return False

print("=" * 80)
print("Configuring Yoast SEO for All Pages")
print("=" * 80 + "\n")

success_count = 0
failure_count = 0

for page_id, title, keyphrase, meta_title, meta_description, index_setting in PAGES_SEO:
    print(f"📄 {title} (ID: {page_id})")
    print(f"   Focus Keyphrase: '{keyphrase}'")
    print(f"   Meta Title: '{meta_title}' ({len(meta_title)} chars)")
    print(f"   Meta Description: '{meta_description}' ({len(meta_description)} chars)")
    print(f"   Indexation: {index_setting.upper()}")

    if update_yoast_seo(page_id, title, keyphrase, meta_title, meta_description, index_setting):
        print(f"   ✅ Success!")
        success_count += 1
    else:
        print(f"   ❌ Failed")
        failure_count += 1

    print()

print("=" * 80)
print(f"✅ Successfully updated: {success_count} pages")
if failure_count > 0:
    print(f"❌ Failed: {failure_count} pages")
print("=" * 80)

print("\n📋 Next Steps:")
print("1. Login to WordPress admin: https://testselector.com/wp-admin")
print("2. Go to: SEO → Search Appearance → Content Types")
print("3. Verify pages are configured correctly")
print("4. Check: SEO → General → Features to ensure XML sitemap is enabled")
print("5. Submit sitemap to Google Search Console: https://testselector.com/sitemap_index.xml")
