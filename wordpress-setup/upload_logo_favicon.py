#!/usr/bin/env python3
"""
Upload logo and favicon files to WordPress
"""

import requests
from requests.auth import HTTPBasicAuth
import os

WP_URL = "https://testselector.com"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Files to upload
ASSETS_DIR = "../assets"
FILES_TO_UPLOAD = [
    ("logo-header.png", "Header logo"),
    ("logo-header@2x.png", "Header logo @2x"),
    ("favicon.ico", "Favicon"),
    ("favicon-16x16.png", "Favicon 16x16"),
    ("favicon-32x32.png", "Favicon 32x32"),
    ("apple-touch-icon.png", "Apple touch icon"),
]

print("=" * 70)
print("Uploading Logo and Favicon to WordPress")
print("=" * 70)

for filename, description in FILES_TO_UPLOAD:
    filepath = os.path.join(ASSETS_DIR, filename)

    if not os.path.exists(filepath):
        print(f"\n❌ {filename} not found at {filepath}")
        continue

    print(f"\n📤 Uploading {filename}...")

    # Upload media file
    with open(filepath, 'rb') as f:
        files = {
            'file': (filename, f, 'image/png' if filename.endswith('.png') else 'image/x-icon')
        }

        response = requests.post(
            f"{WP_URL}/wp-json/wp/v2/media",
            auth=auth,
            files=files,
            data={
                'title': description,
                'alt_text': description
            }
        )

    if response.status_code == 201:
        data = response.json()
        url = data['source_url']
        print(f"   ✅ Uploaded successfully!")
        print(f"   URL: {url}")
    else:
        print(f"   ❌ Upload failed: {response.status_code}")
        print(f"   Error: {response.text}")

print("\n" + "=" * 70)
print("✅ Upload complete!")
print("=" * 70)
print("\nNext steps:")
print("1. Update homepage header to use uploaded logo URL")
print("2. Add favicon links to WordPress site <head>")
print("\nFavicon HTML to add (via theme customizer or plugin):")
print("""
<link rel="icon" type="image/x-icon" href="/wp-content/uploads/favicon.ico">
<link rel="icon" type="image/png" sizes="16x16" href="/wp-content/uploads/favicon-16x16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/wp-content/uploads/favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/wp-content/uploads/apple-touch-icon.png">
""")
print("=" * 70)
