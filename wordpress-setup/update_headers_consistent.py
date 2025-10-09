#!/usr/bin/env python3
"""
Update all page templates with consistent header navigation.
Replaces existing headers with new PRD-compliant header component.
"""

import re
from pathlib import Path

# Read the new header component
header_component_path = Path("templates/_components/header.html")
with open(header_component_path, 'r') as f:
    NEW_HEADER = f.read()

# Pattern to match existing header sections (flexible to handle variations)
HEADER_PATTERN = re.compile(
    r'<!-- Header.*?-->.*?</header>(?:\s*<!--.*?-->)?(?:\s*<script>.*?</script>)?',
    re.DOTALL
)

def update_header_in_file(file_path):
    """Replace existing header with new consistent header."""
    with open(file_path, 'r') as f:
        content = f.read()

    # Check if file has a header
    if not HEADER_PATTERN.search(content):
        print(f"⚠️  No header found in {file_path.name}, skipping")
        return False

    # Replace with new header
    updated_content = HEADER_PATTERN.sub(NEW_HEADER, content)

    # Write back
    with open(file_path, 'w') as f:
        f.write(updated_content)

    print(f"✅ Updated header in {file_path.name}")
    return True

def main():
    """Update headers in all page templates."""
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

    print("Updating headers across all pages...\n")

    updated_count = 0
    for file_path in files_to_update:
        if file_path.exists():
            if update_header_in_file(file_path):
                updated_count += 1
        else:
            print(f"❌ File not found: {file_path}")

    print(f"\n✅ Updated {updated_count}/{len(files_to_update)} files")
    print("\nNext step: Deploy updated pages to WordPress using update_all_pages_nuclear.py")

if __name__ == "__main__":
    main()
