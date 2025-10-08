#!/usr/bin/env python3
"""
Create a blank page template by modifying page template assignment
Since we can't upload PHP files via REST API, we'll use a different approach:
1. Set pages to use the most minimal template available
2. Inject aggressive CSS to hide all WordPress theme elements
3. Make our content full-width
"""

import requests
from requests.auth import HTTPBasicAuth

WP_URL = "https://testselector.com"
USERNAME = "sriram@galvanizeme.com"
PASSWORD = "JcMl vZe9 61CH OkhP U1tE 5eia"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# Ultra-aggressive CSS to completely bypass WordPress theme
NUCLEAR_CSS = """
<style id="testselector-override">
/* NUCLEAR OPTION: Hide ALL WordPress theme elements */

/* WordPress Admin Bar */
#wpadminbar {
    display: none !important;
}

/* WordPress Theme Template Parts - ABSOLUTE COLLAPSE */
.wp-block-template-part,
header.wp-block-template-part,
footer.wp-block-template-part {
    display: none !important;
    position: absolute !important;
    height: 0 !important;
    width: 0 !important;
    overflow: hidden !important;
    left: -9999px !important;
    margin: 0 !important;
    padding: 0 !important;
}

/* WordPress Theme Header - NUCLEAR REMOVAL (but keep .testselector-header) */
.site-header,
header.site-header,
.header,
header:not(.testselector-header),
#masthead,
.masthead,
nav.navbar,
.site-branding,
.site-navigation,
.wp-block-navigation,
.wp-block-site-logo,
.wp-block-site-title,
#site-navigation,
.main-navigation,
/* Twenty Twenty-Five theme specific */
.wp-site-blocks > header:not(.testselector-header),
body > div > header:not(.testselector-header) {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Ensure our header is visible */
header.testselector-header {
    display: block !important;
    visibility: visible !important;
}

/* WordPress Theme Footer - NUCLEAR REMOVAL (but keep .testselector-footer) */
.site-footer,
footer.site-footer,
footer:not(.testselector-footer),
#colophon,
.wp-site-blocks > footer:not(.testselector-footer),
body > div > footer:not(.testselector-footer) {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Ensure our footer is visible */
footer.testselector-footer {
    display: block !important;
    visibility: visible !important;
}

/* WordPress Page Titles - COMPLETE REMOVAL */
.entry-title,
.page-title,
h1.entry-title,
h1.page-title,
.entry-header,
article > header,
.wp-block-post-title,
h1.wp-block-post-title,
body.page .entry-title,
body.page h1.entry-title,
body h1.wp-block-post-title,
/* Hide ALL h1/h2 that WordPress injects outside our content */
body > header,
body > header *,
#page > header,
.site > header,
/* Target WordPress block editor titles specifically */
main > h1:first-child,
article > h1:first-child,
.entry-content > h1:first-child {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    width: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    position: absolute !important;
    left: -9999px !important;
}

/* Remove WordPress Theme Wrapper Spacing */
.wp-site-blocks {
    padding: 0 !important;
    margin: 0 !important;
}

main.wp-block-group {
    margin-top: 0 !important;
    padding-top: 0 !important;
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}

/* Force Full Width - Remove ALL Container Constraints */
.site-content,
#content,
.content-area,
#primary,
.site-main,
main,
.main,
article,
.entry-content,
.page-content {
    max-width: 100% !important;
    width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* Remove WordPress Theme Wrappers */
.container,
.wrap,
.wrapper,
.site-inner,
.inner-wrap {
    max-width: 100% !important;
    width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* Force Body Full Width */
body {
    margin: 0 !important;
    padding: 0 !important;
}

/* Ensure Tailwind Content Renders Full Width */
#testselector-content {
    width: 100vw !important;
    max-width: 100vw !important;
    margin: 0 !important;
    padding: 0 !important;
    position: relative !important;
}

/* Override Any Theme Grid Systems */
.entry-content > * {
    max-width: 100% !important;
}

/* Hide WordPress Theme Sidebars */
.sidebar,
.widget-area,
aside {
    display: none !important;
}

/* Remove WordPress Theme Padding/Margin on Main Content */
body.page article {
    margin: 0 !important;
    padding: 0 !important;
}

/* Force HTML/Body to 100% width */
html, body {
    width: 100% !important;
    max-width: 100% !important;
    overflow-x: hidden !important;
}

/* Apply Inter Font Globally (Tailwind) */
body, p, h1, h2, h3, h4, h5, h6, a, span, div {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

/* Ensure TestSelector Header is Visible */
.testselector-header {
    display: block !important;
}

/* Ensure TestSelector Footer is Visible */
.testselector-footer {
    display: block !important;
}
</style>
"""

def wrap_with_nuclear_override(content_html: str) -> str:
    """
    Wrap content with nuclear CSS override and full Tailwind setup
    CRITICAL: Wrap in Gutenberg HTML block to prevent wpautop from mangling HTML
    """
    full_html = f'''<!-- Favicon (updated compass with cardinal points) -->
<link rel="icon" type="image/png" sizes="32x32" href="https://testselector.com/wp-content/uploads/2025/10/favicon-32x32-3.png">
<link rel="icon" type="image/png" sizes="16x16" href="https://testselector.com/wp-content/uploads/2025/10/favicon-16x16-3.png">
<link rel="apple-touch-icon" sizes="180x180" href="https://testselector.com/wp-content/uploads/2025/10/apple-touch-icon-2.png">

<!-- Tailwind CSS -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Tailwind Config -->
<script>
  tailwind.config = {{
    theme: {{
      extend: {{
        fontFamily: {{
          sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        }},
      }}
    }}
  }}
</script>

<!-- Google Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">

{NUCLEAR_CSS}

<!-- TestSelector Content (NO wrapper header/footer) -->
{content_html}'''

    # Wrap entire HTML in Gutenberg HTML block to prevent wpautop processing
    return f'<!-- wp:html -->\n{full_html}\n<!-- /wp:html -->'

def update_page_with_nuclear_option(page_id: int, title: str, content_html: str) -> bool:
    """Update page with nuclear CSS override"""
    full_content = wrap_with_nuclear_override(content_html)

    page_data = {
        "title": title,
        "content": full_content,
        "status": "publish",
        "template": "wp-custom-template-custom-template-blank"
    }

    response = requests.post(
        f"{WP_URL}/wp-json/wp/v2/pages/{page_id}",
        json=page_data,
        auth=auth
    )

    return response.status_code == 200

# Update homepage
print("="*60)
print("Updating Pages with Nuclear CSS Override")
print("="*60)

# Read home template
with open('templates/home.html', 'r') as f:
    home_content = f.read()

print("\n🏠 Updating homepage...")
if update_page_with_nuclear_option(47, "Home", home_content):
    print("✅ Homepage updated!")
else:
    print("❌ Homepage update failed")

print("\n" + "="*60)
print("✅ Nuclear Option Deployed!")
print("="*60)
print("\nView updated page at: https://testselector.com/home")
print("\nThis should now render without WordPress theme interference.")
