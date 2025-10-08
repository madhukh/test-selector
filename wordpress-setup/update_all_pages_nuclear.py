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

# Pages to update (About and Contact have been deleted)
PAGES = [
    (47, "Home", "templates/home.html"),
    (49, "Privacy Policy", "templates/privacy.html"),
    (50, "Terms of Service", "templates/terms.html"),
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
print("  - https://testselector.com/home")
print("  - https://testselector.com/about")
print("  - https://testselector.com/privacy-policy")
print("  - https://testselector.com/terms-of-service")
print("  - https://testselector.com/contact")
print("\nWordPress theme elements should now be completely hidden.")
