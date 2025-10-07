#!/usr/bin/env python3
"""
Quick analyzer to inspect IELTS page structure
"""

from playwright.sync_api import sync_playwright
import time
import json

url = "https://ielts.org/take-a-test/why-choose-ielts/who-accepts-ielts"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print(f"Navigating to {url}...")
    page.goto(url, wait_until="networkidle")
    time.sleep(3)

    # Look for filter elements
    print("\n=== Looking for country dropdown ===")
    country_selector = page.query_selector("#country, select[name='country'], [data-country]")
    if country_selector:
        print(f"Found country selector: {country_selector}")
        print(f"HTML: {country_selector.outer_html()[:200]}")

    # Look for results
    print("\n=== Looking for results ===")
    results = page.query_selector_all(".result, .organisation, [data-organisation], .card")
    print(f"Found {len(results)} potential result elements")

    if results:
        print("\nFirst result HTML:")
        print(results[0].outer_html()[:500])

    # Check page source for data
    print("\n=== Checking for data in page source ===")
    content = page.content()
    if "data-organisations" in content or "organisations" in content:
        print("Found 'organisations' in page source")

    # Save screenshot
    page.screenshot(path="outputs/logs/ielts_page.png")
    print("\nScreenshot saved to outputs/logs/ielts_page.png")

    input("\nPress Enter to close browser...")
    browser.close()
