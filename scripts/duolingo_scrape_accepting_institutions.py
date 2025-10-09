#!/usr/bin/env python3
"""
Duolingo English Test Accepting Institutions Scraper
Extracts all accepting institutions from englishtest.duolingo.com using infinite scroll
Uses Playwright for web scraping (same approach as IELTS scraper)
"""

import json
import csv
import logging
import time
import random
import uuid
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Set
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('outputs/logs/duolingo_scrape.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DuolingoScraper:
    """Scrapes Duolingo accepting institutions using infinite scroll"""

    BASE_URL = "https://englishtest.duolingo.com/test_takers/accepting_institutions"
    RETRY_ATTEMPTS = 2
    DELAY_MIN = 2
    DELAY_MAX = 4
    SCROLL_TIMEOUT = 30000  # 30 seconds
    PAGE_LOAD_TIMEOUT = 60000  # 60 seconds

    # CSS Selectors (will be auto-detected or manually provided)
    DEFAULT_SELECTORS = {
        'institution_card': [
            'div.institution-card',
            'div[class*="institution"]',
            'div[class*="card"]',
            'li[class*="institution"]',
            '.university-card',
            '[data-testid*="institution"]'
        ],
        'institution_name': [
            '.institution-name',
            '.name',
            'h3',
            'h2',
            '[class*="name"]',
            '[data-testid*="name"]'
        ],
        'location': [
            '.location',
            '.city',
            '.country',
            '[class*="location"]',
            '[class*="address"]',
            'span.text-gray-600',
            '.text-sm'
        ]
    }

    def __init__(self, pilot_mode: bool = False, pilot_scrolls: int = 10, manual_selectors: Optional[Dict] = None):
        self.pilot_mode = pilot_mode
        self.pilot_scrolls = pilot_scrolls
        self.crawl_run_id = str(uuid.uuid4())
        self.start_time = datetime.now()

        # Manual selectors override
        self.manual_selectors = manual_selectors or {}

        # Setup paths
        self.output_dir = Path("outputs")
        self.mappings_dir = self.output_dir / "mappings"
        self.logs_dir = self.output_dir / "logs"

        # Create directories
        for dir_path in [self.output_dir, self.mappings_dir, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup files
        self.jsonl_file = self.mappings_dir / "duolingo_orgs_raw.jsonl"
        self.csv_file = self.mappings_dir / "duolingo_orgs_raw.csv"
        self.canonical_file = self.output_dir / "duolingo_orgs_canonical.csv"

        # Browser instances
        self.playwright = None
        self.browser = None
        self.page = None

        # Track seen institutions (for deduplication during scraping)
        self.seen_institutions: Set[tuple] = set()

        # Statistics
        self.stats = {
            "scrolls_performed": 0,
            "orgs_extracted": 0,
            "duplicates_skipped": 0,
            "errors": 0,
            "selector_found": None
        }

        logger.info(f"Initialized Duolingo Scraper (Run ID: {self.crawl_run_id})")
        logger.info(f"Pilot mode: {self.pilot_mode}")
        if self.pilot_mode:
            logger.info(f"Pilot scrolls: {self.pilot_scrolls}")

    def setup_browser(self):
        """Initialize Playwright browser"""
        if not self.playwright:
            logger.info("Initializing browser...")
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(
                headless=True,
                args=[
                    '--disable-blink-features=AutomationControlled',
                    '--no-sandbox'
                ]
            )
            context = self.browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            )
            self.page = context.new_page()
            logger.info("Browser initialized")

    def close_browser(self):
        """Close Playwright browser"""
        if self.page:
            self.page.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        logger.info("Browser closed")

    def polite_delay(self):
        """Random delay between scrolls for polite crawling"""
        delay = random.uniform(self.DELAY_MIN, self.DELAY_MAX)
        logger.info(f"Waiting {delay:.1f}s before next scroll...")
        time.sleep(delay)

    def detect_selectors(self) -> Dict[str, str]:
        """
        Auto-detect CSS selectors for institution cards and data fields
        Returns dict with 'card', 'name', 'location' selectors or None if detection fails
        """
        logger.info("Attempting to auto-detect CSS selectors...")

        # Check manual selectors first
        if self.manual_selectors:
            logger.info("Using manually provided selectors")
            return self.manual_selectors

        detected = {}

        # Try to find institution cards
        for selector in self.DEFAULT_SELECTORS['institution_card']:
            try:
                elements = self.page.query_selector_all(selector)
                if len(elements) > 5:  # At least 5 cards should be visible
                    detected['card'] = selector
                    logger.info(f"✓ Found institution cards: {selector} ({len(elements)} elements)")
                    break
            except Exception as e:
                continue

        if not detected.get('card'):
            logger.error("❌ Could not auto-detect institution card selector")
            logger.error("Please inspect the page manually and provide CSS selectors")
            logger.error("Run: await page.goto('https://englishtest.duolingo.com/test_takers/accepting_institutions')")
            logger.error("Then use browser DevTools to find selectors for:")
            logger.error("  1. Institution card container (e.g., 'div.institution-card')")
            logger.error("  2. Institution name element")
            logger.error("  3. Location/address element")
            return None

        # Try to find name within first card
        first_card = self.page.query_selector(detected['card'])
        for selector in self.DEFAULT_SELECTORS['institution_name']:
            try:
                name_el = first_card.query_selector(selector)
                if name_el and len(name_el.inner_text().strip()) > 3:
                    detected['name'] = selector
                    logger.info(f"✓ Found institution name: {selector}")
                    break
            except Exception:
                continue

        # Try to find location within first card
        for selector in self.DEFAULT_SELECTORS['location']:
            try:
                loc_el = first_card.query_selector(selector)
                if loc_el and len(loc_el.inner_text().strip()) > 2:
                    detected['location'] = selector
                    logger.info(f"✓ Found location: {selector}")
                    break
            except Exception:
                continue

        if not detected.get('name') or not detected.get('location'):
            logger.warning("⚠️  Could not auto-detect all field selectors")
            logger.warning(f"Detected: {detected}")
            return None

        return detected

    def extract_visible_institutions(self, scroll_index: int, selectors: Dict[str, str]) -> List[Dict]:
        """
        Extract all currently visible institutions from the page
        Returns list of institution dicts
        """
        institutions = []

        try:
            cards = self.page.query_selector_all(selectors['card'])
            logger.info(f"Found {len(cards)} institution cards on screen")

            for idx, card in enumerate(cards):
                try:
                    # Extract institution name
                    name_el = card.query_selector(selectors['name'])
                    org_name = name_el.inner_text().strip() if name_el else ""

                    # Extract location
                    loc_el = card.query_selector(selectors['location'])
                    location_text = loc_el.inner_text().strip() if loc_el else ""

                    # Validate required fields
                    if not org_name:
                        logger.debug(f"Card {idx + 1}: Missing institution name, skipping")
                        continue

                    # Create dedup key
                    dedup_key = (org_name.lower().strip(), location_text.lower().strip())

                    # Skip if already seen
                    if dedup_key in self.seen_institutions:
                        self.stats["duplicates_skipped"] += 1
                        continue

                    # Mark as seen
                    self.seen_institutions.add(dedup_key)

                    institutions.append({
                        "organisation_name": org_name,
                        "location_text": location_text
                    })

                    logger.debug(f"  ✓ Card {idx + 1}: {org_name} - {location_text}")

                except Exception as e:
                    logger.error(f"Error extracting card {idx + 1}: {str(e)}")
                    continue

            logger.info(f"Extracted {len(institutions)} new institutions (skipped {self.stats['duplicates_skipped']} duplicates)")

        except Exception as e:
            logger.error(f"Error extracting institutions: {str(e)}")
            self.stats["errors"] += 1

        return institutions

    def click_next_page(self) -> bool:
        """
        Click the next page button
        Returns True if successful, False if no more pages
        """
        try:
            # Look for next page button (right arrow SVG button)
            next_button_selectors = [
                'button._21s5C',  # The class from the HTML you provided
                'button:has(svg path[d*="17.2929"])',  # Button containing right arrow SVG
                'button[class*="LegacyButtonBase"]:has(svg)',  # Generic button with SVG
            ]

            for selector in next_button_selectors:
                try:
                    buttons = self.page.query_selector_all(selector)
                    # Usually the first button is "next" (right arrow)
                    for button in buttons:
                        if button.is_visible() and not button.is_disabled():
                            # Check if it's the right arrow (not left)
                            svg_path = button.query_selector('svg path')
                            if svg_path:
                                d_attr = svg_path.get_attribute('d')
                                # Right arrow has "17.2929" in path, left has "6.70711"
                                if d_attr and "17.2929" in d_attr:
                                    logger.info("Clicking next page button...")
                                    button.click()
                                    time.sleep(random.uniform(2, 4))
                                    return True
                except Exception as e:
                    logger.debug(f"Selector {selector} failed: {str(e)}")
                    continue

            logger.info("No next page button found or button is disabled")
            return False

        except Exception as e:
            logger.error(f"Error clicking next page: {str(e)}")
            self.stats["errors"] += 1
            return False

    def save_institution(self, org_data: Dict, scroll_index: int):
        """Save a single institution record with metadata"""
        record = {
            "organisation_name": org_data["organisation_name"].strip(),
            "location_text": org_data["location_text"].strip(),
            "source_url": self.BASE_URL,
            "scroll_index": scroll_index,
            "first_seen_at": datetime.now().isoformat(),
            "crawl_run_id": self.crawl_run_id
        }

        # Save to JSONL
        with open(self.jsonl_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(record, ensure_ascii=False) + '\n')

        # Save to CSV
        fieldnames = [
            "organisation_name", "location_text",
            "source_url", "scroll_index", "first_seen_at", "crawl_run_id"
        ]

        file_exists = self.csv_file.exists() and self.csv_file.stat().st_size > 0
        with open(self.csv_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)

        self.stats["orgs_extracted"] += 1

    def run(self):
        """Main crawl execution with infinite scroll"""
        logger.info("=" * 60)
        logger.info("Starting Duolingo Accepting Institutions Crawl")
        logger.info("=" * 60)

        try:
            # Setup browser
            self.setup_browser()

            # Navigate to page
            logger.info(f"Navigating to {self.BASE_URL}...")
            self.page.goto(self.BASE_URL, wait_until="networkidle", timeout=self.PAGE_LOAD_TIMEOUT)
            logger.info("Page loaded")

            # Wait for initial content
            time.sleep(5)

            # Auto-detect selectors
            selectors = self.detect_selectors()

            if not selectors:
                logger.error("=" * 60)
                logger.error("MANUAL INTERVENTION REQUIRED")
                logger.error("=" * 60)
                logger.error("Could not auto-detect CSS selectors.")
                logger.error("Please inspect the website manually:")
                logger.error("")
                logger.error("1. Open https://englishtest.duolingo.com/test_takers/accepting_institutions")
                logger.error("2. Right-click on an institution card → Inspect Element")
                logger.error("3. Find CSS selectors for:")
                logger.error("   - Institution card container")
                logger.error("   - Institution name element")
                logger.error("   - Location/city element")
                logger.error("")
                logger.error("Then re-run with: --selectors 'card_selector,name_selector,location_selector'")
                return

            self.stats["selector_found"] = selectors
            logger.info("=" * 60)
            logger.info("Using selectors:")
            for key, value in selectors.items():
                logger.info(f"  {key}: {value}")
            logger.info("=" * 60)

            page_number = 1
            max_pages = self.pilot_scrolls if self.pilot_mode else 500  # Max 500 pages (there are 403 total)
            no_new_content_count = 0
            max_no_new_content = 3  # Stop after 3 consecutive pages with no new content

            while page_number <= max_pages:
                logger.info(f"\n{'=' * 60}")
                logger.info(f"Page {page_number}/{max_pages}")
                logger.info('=' * 60)

                # Extract visible institutions
                institutions = self.extract_visible_institutions(page_number - 1, selectors)

                # Save each institution
                for org in institutions:
                    self.save_institution(org, page_number - 1)

                # Check if we got new content
                if len(institutions) == 0:
                    no_new_content_count += 1
                    logger.warning(f"No new institutions found ({no_new_content_count}/{max_no_new_content})")

                    if no_new_content_count >= max_no_new_content:
                        logger.info("No new content after multiple pages, assuming end of list")
                        break
                else:
                    no_new_content_count = 0  # Reset counter

                # Move to next page
                has_more = self.click_next_page()
                self.stats["scrolls_performed"] += 1  # Keep stat name for backwards compatibility
                page_number += 1

                if not has_more:
                    logger.info("No more pages available")
                    break

                if page_number > max_pages:
                    if self.pilot_mode:
                        logger.info(f"Pilot limit reached ({max_pages} pages)")
                    else:
                        logger.info("Maximum pages reached")
                    break

                # Polite delay before next page
                self.polite_delay()

            # Generate canonical output
            logger.info("\nGenerating canonical output...")
            self.generate_canonical()

            # Show summary and preview
            self.show_summary()
            self.show_preview()

        except Exception as e:
            logger.error(f"Fatal error during crawl: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            self.close_browser()

    def generate_canonical(self):
        """Generate deduplicated and normalized canonical CSV"""
        logger.info("=" * 60)
        logger.info("Generating canonical output...")
        logger.info("=" * 60)

        # Load all institutions
        orgs = []
        if self.jsonl_file.exists():
            with open(self.jsonl_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        orgs.append(json.loads(line))

        logger.info(f"Loaded {len(orgs)} raw records")

        if not orgs:
            logger.warning("No records to process")
            return

        # Normalize and deduplicate
        seen = set()
        canonical = []

        for org in orgs:
            # Normalize name
            name = org['organisation_name'].strip()
            name = ' '.join(name.split())  # Collapse multiple spaces

            # Normalize location
            location = org['location_text'].strip()
            location = ' '.join(location.split())

            # Create dedup key
            key = (name.lower(), location.lower())

            if key not in seen:
                seen.add(key)
                org['organisation_name'] = name
                org['location_text'] = location
                canonical.append(org)

        logger.info(f"After deduplication: {len(canonical)} unique records")

        # Write canonical CSV
        fieldnames = [
            "organisation_name", "location_text",
            "first_seen_at", "crawl_run_id"
        ]

        with open(self.canonical_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(canonical)

        logger.info(f"Canonical output saved to: {self.canonical_file}")

    def show_preview(self, limit: int = 20):
        """Show preview of extracted data"""
        logger.info(f"\n{'=' * 80}")
        logger.info(f"PREVIEW: First {limit} institutions")
        logger.info('=' * 80)

        if not self.jsonl_file.exists():
            logger.warning("No data file found")
            return

        with open(self.jsonl_file, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if i >= limit:
                    break
                if line.strip():
                    org = json.loads(line)
                    logger.info(f"\n{i + 1}. {org['organisation_name']}")
                    logger.info(f"   Location: {org['location_text']}")
                    logger.info(f"   Scroll: {org['scroll_index']}")

    def show_summary(self):
        """Show crawl summary statistics"""
        elapsed = (datetime.now() - self.start_time).total_seconds()

        logger.info("\n" + "=" * 60)
        logger.info("CRAWL SUMMARY")
        logger.info("=" * 60)
        logger.info(f"Run ID: {self.crawl_run_id}")
        logger.info(f"Scrolls performed: {self.stats['scrolls_performed']}")
        logger.info(f"Organizations extracted: {self.stats['orgs_extracted']}")
        logger.info(f"Duplicates skipped: {self.stats['duplicates_skipped']}")
        logger.info(f"Errors: {self.stats['errors']}")
        logger.info(f"Elapsed time: {elapsed / 60:.1f} minutes")

        if self.pilot_mode:
            logger.info(f"\n✓ Pilot completed: {self.stats['orgs_extracted']} institutions extracted")
            logger.info(f"If results look good, re-run without --pilot flag for full scrape")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Scrape Duolingo accepting institutions')
    parser.add_argument('--pilot', action='store_true', help='Run in pilot mode (~100 institutions)')
    parser.add_argument('--scrolls', type=int, default=10, help='Number of scrolls for pilot mode')
    parser.add_argument('--full', action='store_true', help='Run full crawl (all institutions)')
    parser.add_argument('--selectors', type=str, help='Manual CSS selectors: card,name,location')

    args = parser.parse_args()

    # Parse manual selectors if provided
    manual_selectors = None
    if args.selectors:
        parts = args.selectors.split(',')
        if len(parts) == 3:
            manual_selectors = {
                'card': parts[0].strip(),
                'name': parts[1].strip(),
                'location': parts[2].strip()
            }
            logger.info(f"Using manual selectors: {manual_selectors}")

    if args.full:
        scraper = DuolingoScraper(pilot_mode=False, manual_selectors=manual_selectors)
    else:
        scraper = DuolingoScraper(pilot_mode=True, pilot_scrolls=args.scrolls, manual_selectors=manual_selectors)

    scraper.run()


if __name__ == "__main__":
    main()
