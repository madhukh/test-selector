#!/usr/bin/env python3
"""
Deploy Quiz Page to WordPress

This script creates or updates the quiz page on WordPress using the REST API.
"""

import requests
from requests.auth import HTTPBasicAuth
import sys
from pathlib import Path

def load_credentials():
    """Load WordPress credentials from .wp-credentials file"""
    creds_file = Path(__file__).parent / '.wp-credentials'

    if not creds_file.exists():
        print("❌ Error: .wp-credentials file not found")
        print("   Create the file with:")
        print("   WP_URL=https://testselector.com")
        print("   WP_USER=your_username")
        print("   WP_PASS=your_application_password")
        sys.exit(1)

    with open(creds_file, 'r') as f:
        lines = f.readlines()

    credentials = {}
    for line in lines:
        if '=' in line:
            key, value = line.strip().split('=', 1)
            credentials[key] = value

    return credentials['WP_URL'], credentials['WP_USER'], credentials['WP_PASS']

def load_quiz_page_html():
    """Load quiz page HTML template"""
    template_file = Path(__file__).parent / 'templates' / 'quiz-page.html'

    if not template_file.exists():
        print(f"❌ Error: Template file not found: {template_file}")
        sys.exit(1)

    with open(template_file, 'r') as f:
        return f.read()

def deploy_quiz_page(wp_url, wp_user, wp_pass, content, dry_run=False):
    """Deploy quiz page to WordPress"""

    auth = HTTPBasicAuth(wp_user, wp_pass)

    # Wrap content in Gutenberg HTML block
    wrapped_content = f"<!-- wp:html -->\n{content}\n<!-- /wp:html -->"

    # Page configuration
    page_data = {
        "title": "Take the Quiz",
        "content": wrapped_content,
        "status": "publish",
        "slug": "quiz",
        "template": "wp-custom-template-custom-template-blank",
        "meta": {
            "description": "Take our 3-minute quiz to get personalized TOEFL, IELTS, PTE or Duolingo English Test recommendations."
        }
    }

    if dry_run:
        print("🔍 DRY RUN MODE - No changes will be made")
        print(f"\nWould deploy to: {wp_url}/quiz")
        print(f"Content length: {len(content)} characters")
        print(f"Wrapped content length: {len(wrapped_content)} characters")
        return

    print(f"🔍 Checking if quiz page already exists...")

    # Check if page exists
    response = requests.get(
        f"{wp_url}/wp-json/wp/v2/pages?slug=quiz",
        auth=auth
    )

    if response.status_code != 200:
        print(f"❌ Error checking existing pages: {response.status_code}")
        print(response.text)
        sys.exit(1)

    existing_pages = response.json()

    if existing_pages:
        # Update existing page
        page_id = existing_pages[0]['id']
        print(f"📝 Updating existing quiz page (ID: {page_id})...")

        response = requests.post(
            f"{wp_url}/wp-json/wp/v2/pages/{page_id}",
            json=page_data,
            auth=auth
        )
    else:
        # Create new page
        print(f"✨ Creating new quiz page...")

        response = requests.post(
            f"{wp_url}/wp-json/wp/v2/pages",
            json=page_data,
            auth=auth
        )

    if response.status_code in [200, 201]:
        page_info = response.json()
        print(f"\n✅ Quiz page deployed successfully!")
        print(f"   Page ID: {page_info['id']}")
        print(f"   URL: {page_info['link']}")
        print(f"   Status: {page_info['status']}")
        print(f"\n🎯 Test the quiz: {wp_url}/quiz")
    else:
        print(f"\n❌ Error deploying page: {response.status_code}")
        print(response.text)
        sys.exit(1)

def main():
    """Main deployment function"""

    print("=" * 60)
    print("  TestSelector Quiz - WordPress Deployment")
    print("=" * 60)
    print()

    # Check for dry-run flag
    dry_run = '--dry-run' in sys.argv

    try:
        # Load credentials
        print("🔑 Loading WordPress credentials...")
        wp_url, wp_user, wp_pass = load_credentials()
        print(f"   URL: {wp_url}")
        print(f"   User: {wp_user}")

        # Load quiz page template
        print("\n📄 Loading quiz page template...")
        content = load_quiz_page_html()
        print(f"   Template loaded: {len(content)} characters")

        # Deploy page
        print(f"\n🚀 Deploying quiz page...")
        deploy_quiz_page(wp_url, wp_user, wp_pass, content, dry_run)

        if not dry_run:
            print("\n" + "=" * 60)
            print("  Deployment Complete!")
            print("=" * 60)
            print("\nNext steps:")
            print("1. Visit the quiz page and test all 11 questions")
            print("2. Test lead capture modal with E.164 phone validation")
            print("3. Verify results page displays correctly")
            print("4. Test on mobile devices")
            print("\nMonitoring:")
            print("- Check browser console for errors")
            print("- Monitor backend API logs")
            print("- Track user completion rates")

    except KeyboardInterrupt:
        print("\n\n⚠️  Deployment cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
