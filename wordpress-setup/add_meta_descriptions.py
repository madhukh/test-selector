#!/usr/bin/env python3
"""
Add SEO meta descriptions to all WordPress pages via REST API
Meta descriptions defined in CLAUDE.md (150-160 characters, keyword-optimized)
"""

import requests
from requests.auth import HTTPBasicAuth
import os

# WordPress credentials
WP_URL = "https://testselector.com"

# Read credentials from .wp-credentials file
credentials_path = os.path.join(os.path.dirname(__file__), '.wp-credentials')
try:
    with open(credentials_path, 'r') as f:
        creds = f.read().strip().split(':')
        WP_USERNAME = creds[0]
        WP_APP_PASSWORD = creds[1]
except FileNotFoundError:
    print(f"❌ Error: .wp-credentials file not found at {credentials_path}")
    exit(1)

auth = HTTPBasicAuth(WP_USERNAME, WP_APP_PASSWORD)

# Meta descriptions (150-160 characters, keyword-optimized)
META_DESCRIPTIONS = {
    47: {  # Homepage
        "name": "Homepage",
        "meta_description": "Find your perfect English test in 3 minutes. Get personalized TOEFL, IELTS, PTE or Duolingo recommendations based on your study destination, timeline and goals."
    },
    136: {  # TOEFL Guide
        "name": "TOEFL Guide",
        "meta_description": "Complete TOEFL iBT guide 2025: test format, scoring, acceptance, prep tips. Learn if TOEFL is right for your study abroad goals in USA, Canada, UK."
    },
    137: {  # IELTS Guide
        "name": "IELTS Guide",
        "meta_description": "Complete IELTS Academic guide 2025: test format, band scores, acceptance, preparation. Perfect for UK, Australia, Canada university applications."
    },
    138: {  # PTE Guide
        "name": "PTE Guide",
        "meta_description": "Complete PTE Academic guide 2025: AI scoring, 48-hour results, test format. Fast, fair English test for Australia, UK and New Zealand universities."
    },
    140: {  # Duolingo Guide
        "name": "Duolingo English Test Guide",
        "meta_description": "Complete Duolingo English Test guide 2025: $59 at-home test, 1-hour duration, 48-hour results. Affordable English proficiency for study abroad."
    },
    49: {  # Privacy Policy
        "name": "Privacy Policy",
        "meta_description": "TestSelector.com Privacy Policy: How we collect, use and protect your data. GDPR-compliant privacy practices for our English test recommendation quiz."
    },
    50: {  # Terms of Service
        "name": "Terms of Service",
        "meta_description": "TestSelector.com Terms of Service: User responsibilities, disclaimers and legal information for our free English test recommendation service."
    }
}

def update_page_meta(page_id, meta_description):
    """Update page meta description using Yoast SEO meta field"""
    url = f"{WP_URL}/wp-json/wp/v2/pages/{page_id}"

    # WordPress uses the 'excerpt' field for meta descriptions when Yoast is not available
    # We'll use the excerpt field which WordPress and most SEO plugins recognize
    data = {
        "excerpt": meta_description
    }

    try:
        response = requests.post(url, json=data, auth=auth)
        response.raise_for_status()
        return True, "Success"
    except requests.exceptions.RequestException as e:
        return False, str(e)

def main():
    print("🔍 Adding SEO Meta Descriptions to WordPress Pages\n")
    print("=" * 70)

    success_count = 0
    total_count = len(META_DESCRIPTIONS)

    for page_id, info in META_DESCRIPTIONS.items():
        name = info['name']
        meta_desc = info['meta_description']
        char_count = len(meta_desc)

        print(f"\n📄 {name} (Page ID: {page_id})")
        print(f"   Meta: {meta_desc}")
        print(f"   Length: {char_count} chars", end=" ")

        # Validate length
        if 150 <= char_count <= 160:
            print("✅")
        else:
            print("⚠️  (outside 150-160 range)")

        # Update via API
        success, message = update_page_meta(page_id, meta_desc)

        if success:
            print(f"   Status: ✅ Updated successfully")
            success_count += 1
        else:
            print(f"   Status: ❌ Failed - {message}")

    print("\n" + "=" * 70)
    print(f"\n✅ Completed: {success_count}/{total_count} pages updated successfully")

    if success_count == total_count:
        print("\n🎉 All meta descriptions added successfully!")
        print("\nNext steps:")
        print("  1. Install Yoast SEO or RankMath plugin for advanced SEO features")
        print("  2. Add schema markup (Organization, FAQPage, Article)")
        print("  3. Implement internal linking between test guides")
        print("  4. Set up Google Analytics 4 and Search Console")
    else:
        print(f"\n⚠️  {total_count - success_count} pages failed to update")

if __name__ == "__main__":
    main()
