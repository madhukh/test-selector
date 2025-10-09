#!/usr/bin/env python3
"""
Update all page templates with consistent, comprehensive footer.
Replaces existing minimal footers with rich 4-column footer.
"""

import re
from pathlib import Path

# Read the new footer component
footer_component_path = Path("templates/_components/footer.html")
with open(footer_component_path, 'r') as f:
    NEW_FOOTER = f.read()

# Pattern to match existing footer sections
FOOTER_PATTERN = re.compile(
    r'<footer[^>]*testselector-footer[^>]*>.*?</footer>',
    re.DOTALL
)

def update_footer_in_file(file_path):
    """Replace existing footer with new consistent footer."""
    with open(file_path, 'r') as f:
        content = f.read()

    # Check if file has a footer
    if not FOOTER_PATTERN.search(content):
        print(f"⚠️  No footer found in {file_path.name}, skipping")
        return False

    # Replace with new footer
    updated_content = FOOTER_PATTERN.sub(NEW_FOOTER, content)

    # Write back
    with open(file_path, 'w') as f:
        f.write(updated_content)

    print(f"✅ Updated footer in {file_path.name}")
    return True

def main():
    """Update footers in all page templates."""
    templates_dir = Path("templates")

    # Files to update
    files_to_update = [
        templates_dir / "homepage" / "home.html",
        templates_dir / "test-guides" / "toefl.html",
        templates_dir / "test-guides" / "ielts.html",
        templates_dir / "test-guides" / "pte.html",
        templates_dir / "test-guides" / "duolingo.html",
        templates_dir / "supporting-pages" / "privacy.html",
        templates_dir / "supporting-pages" / "terms.html",
    ]

    print("Updating footers across all pages...\n")

    updated_count = 0
    for file_path in files_to_update:
        if file_path.exists():
            if update_footer_in_file(file_path):
                updated_count += 1
        else:
            print(f"❌ File not found: {file_path}")

    print(f"\n✅ Updated {updated_count}/{len(files_to_update)} files")
    print("\nNext step: Deploy updated pages to WordPress using update_all_pages_nuclear.py")

if __name__ == "__main__":
    main()
