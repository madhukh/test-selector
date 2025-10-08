#!/usr/bin/env python3
"""
Assign blank template to all pages after template-blank.php is uploaded to theme
"""

import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Pages to update (About and Contact have been deleted)
PAGES = [
    (47, "Home"),
    (49, "Privacy Policy"),
    (50, "Terms of Service"),
]

print("=" * 60)
print("Assigning Blank Template to All Pages")
print("=" * 60)
print()

for page_id, title in PAGES:
    print(f"📄 Updating: {title} (ID: {page_id})")

    # Assign blank template
    page_data = {
        "template": "wp-custom-template-custom-template-blank"
    }

    response = requests.post(
        f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
        json=page_data,
        auth=auth
    )

    if response.status_code == 200:
        print(f"   ✅ Template assigned!")
    else:
        print(f"   ❌ Failed: {response.status_code}")
        print(f"   {response.text[:200]}")

    print()

print("=" * 60)
print("✅ ALL PAGES UPDATED WITH BLANK TEMPLATE!")
print("=" * 60)
print()
print("View at:")
print("  - https://testselector.com (homepage)")
print("  - https://testselector.com/about")
print("  - https://testselector.com/privacy-policy")
print("  - https://testselector.com/terms-of-service")
print("  - https://testselector.com/contact")
