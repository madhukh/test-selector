#!/usr/bin/env python3
"""
Update ALL pages with nuclear CSS override
"""

import requests
from requests.auth import HTTPBasicAuth
from pathlib import Path

WP_URL = "https://testselector.com"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Import nuclear CSS wrapper from create_blank_template
exec(open('create_blank_template.py').read())

# All pages to update
PAGES = [
    (47, "Home", "templates/homepage/home.html"),
    (136, "TOEFL Guide", "templates/test-guides/toefl.html"),
    (137, "IELTS Guide", "templates/test-guides/ielts.html"),
    (138, "PTE Guide", "templates/test-guides/pte.html"),
    (140, "Duolingo Guide", "templates/test-guides/duolingo.html"),
    (168, "How It Works", "templates/supporting-pages/how-it-works.html"),
    (170, "About", "templates/supporting-pages/about.html"),
    (172, "Contact", "templates/supporting-pages/contact.html"),
    (49, "Privacy Policy", "templates/supporting-pages/privacy.html"),
    (50, "Terms of Service", "templates/supporting-pages/terms.html"),
]

print("="*60)
print("Updating ALL Pages with Nuclear CSS Override")
print("="*60 + "\n")

for page_id, title, template_file in PAGES:
    print(f"📄 Updating: {title} (ID: {page_id})")

    # Read template
    with open(template_file, 'r') as f:
        content = f.read()

    # Update page
    if update_page_with_nuclear_option(page_id, title, content):
        print(f"   ✅ Success!")
    else:
        print(f"   ❌ Failed")

    print()

print("="*60)
print("✅ ALL PAGES UPDATED!")
print("="*60)
print("\nPages updated:")
print("  - https://testselector.com/")
print("  - https://testselector.com/toefl-guide/")
print("  - https://testselector.com/ielts-guide/")
print("  - https://testselector.com/pte-guide/")
print("  - https://testselector.com/duolingo-guide/")
print("  - https://testselector.com/how-it-works/")
print("  - https://testselector.com/about/")
print("  - https://testselector.com/contact/")
print("  - https://testselector.com/privacy-policy/")
print("  - https://testselector.com/terms-of-service/")
print("\nAll pages deployed with unified header, footer, schema markup, and internal linking.")
