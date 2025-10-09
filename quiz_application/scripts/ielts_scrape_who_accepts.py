#!/usr/bin/env python3
"""
IELTS Who Accepts IELTS Scraper
Extracts all recognizing organizations from ielts.org across all pages
Uses Playwright for web scraping (same approach as TOEFL scraper)
"""

import json
import csv
import logging
import time
import random
import uuid
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
import sys
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('outputs/logs/ielts_scrape.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class IELTSScraper:
    """Scrapes IELTS accepting organizations using Playwright"""

    BASE_URL = "https://ielts.org/take-a-test/why-choose-ielts/who-accepts-ielts"
    RETRY_ATTEMPTS = 3
    DELAY_MIN = 2
    DELAY_MAX = 4
    CARDS_PER_PAGE = 8
    PAGE_TIMEOUT = 60000  # 60 seconds

    def __init__(self, pilot_mode: bool = False, pilot_pages: int = 3, start_page: int = 1):
        self.pilot_mode = pilot_mode
        self.pilot_pages = pilot_pages
        self.start_page = start_page
        self.crawl_run_id = str(uuid.uuid4())
        self.start_time = datetime.now()

        # Setup paths
        self.output_dir = Path("outputs")
        self.mappings_dir = self.output_dir / "mappings"
        self.logs_dir = self.output_dir / "logs"

        # Create directories
        for dir_path in [self.output_dir, self.mappings_dir, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup files
        self.jsonl_file = self.mappings_dir / "ielts_orgs_raw.jsonl"
        self.csv_file = self.mappings_dir / "ielts_orgs_raw.csv"
        self.canonical_file = self.output_dir / "ielts_orgs_canonical.csv"

        # Browser instances
        self.playwright = None
        self.browser = None
        self.page = None

        # Statistics
        self.stats = {
            "pages_processed": 0,
            "orgs_extracted": 0,
            "errors": 0,
            "by_type": {}
        }

        logger.info(f"Initialized IELTS Scraper (Run ID: {self.crawl_run_id})")
        logger.info(f"Pilot mode: {self.pilot_mode}")
        if self.pilot_mode:
            logger.info(f"Pilot pages: {self.pilot_pages}")

    def setup_browser(self):
        """Initialize Playwright browser"""
        if not self.playwright:
            logger.info("Initializing browser...")
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=True)
            self.page = self.browser.new_page()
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
        """Random delay between requests for polite crawling"""
        delay = random.uniform(self.DELAY_MIN, self.DELAY_MAX)
        logger.info(f"Waiting {delay:.1f}s...")
        time.sleep(delay)

    def extract_page_organizations(self, page_number: int) -> Tuple[List[Dict], bool]:
        """
        Extract organizations from a specific page with retry logic

        Returns: (list of orgs, has_next_page)
        """
        page_url = f"{self.BASE_URL}?page={page_number}" if page_number > 1 else self.BASE_URL

        for attempt in range(1, self.RETRY_ATTEMPTS + 1):
            try:
                if attempt > 1:
                    logger.info(f"Retry attempt {attempt}/{self.RETRY_ATTEMPTS} for page {page_number}")
                    time.sleep(5)  # Wait before retry

                logger.info(f"Navigating to page {page_number}...")
                self.page.goto(page_url, wait_until="networkidle", timeout=self.PAGE_TIMEOUT)
                time.sleep(2)

                # Wait for organization cards to load
                self.page.wait_for_selector(".organisation-card", timeout=10000)
                logger.info(f"Page {page_number} loaded successfully")

                # Extract all organization cards
                cards = self.page.query_selector_all(".organisation-card")
                logger.info(f"Found {len(cards)} organization cards on page {page_number}")

                organizations = []

                for idx, card in enumerate(cards):
                    try:
                        # Extract organization type
                        type_el = card.query_selector(".organisation-card__organisation-type")
                        org_type = type_el.inner_text().strip() if type_el else ""

                        # Extract organization name
                        name_el = card.query_selector(".organisation-card__title")
                        org_name = name_el.inner_text().strip() if name_el else ""

                        # Extract city
                        city_el = card.query_selector(".organisation-card__address-wrapper-city")
                        city = city_el.inner_text().replace("|", "").strip() if city_el else ""

                        # Extract state (if present)
                        state_el = card.query_selector(".organisation-card__address-wrapper-state")
                        state = state_el.inner_text().replace("|", "").strip() if state_el else ""

                        # Extract country
                        country_el = card.query_selector(".organisation-card__address-wrapper-country")
                        country = country_el.inner_text().strip() if country_el else ""

                        # Build location text
                        location_parts = [part for part in [city, state, country] if part]
                        location_text = ", ".join(location_parts)

                        if org_name and org_type:
                            organizations.append({
                                "name": org_name,
                                "type": org_type,
                                "location": location_text
                            })
                            logger.debug(f"  Card {idx + 1}: {org_name} ({org_type}) - {location_text}")
                        else:
                            logger.warning(f"  Card {idx + 1}: Missing required fields (name or type)")

                    except Exception as e:
                        logger.error(f"Error extracting card {idx + 1}: {str(e)}")
                        continue

                # Check if there's a next page button
                has_next = self.check_next_page()

                logger.info(f"Extracted {len(organizations)} organizations from page {page_number}")
                logger.info(f"Has next page: {has_next}")

                return organizations, has_next

            except PlaywrightTimeout as e:
                self.stats["errors"] += 1
                if attempt < self.RETRY_ATTEMPTS:
                    logger.warning(f"Timeout on page {page_number} (attempt {attempt}/{self.RETRY_ATTEMPTS}): {str(e)}")
                    continue
                else:
                    logger.error(f"Failed to load page {page_number} after {self.RETRY_ATTEMPTS} attempts")
                    return [], False
            except Exception as e:
                self.stats["errors"] += 1
                if attempt < self.RETRY_ATTEMPTS:
                    logger.warning(f"Error on page {page_number} (attempt {attempt}/{self.RETRY_ATTEMPTS}): {str(e)}")
                    continue
                else:
                    logger.error(f"Failed to extract page {page_number} after {self.RETRY_ATTEMPTS} attempts")
                    return [], False

        # If we get here, all retries failed
        return [], False

    def check_next_page(self) -> bool:
        """Check if there's a next page button available"""
        try:
            # Look for the next arrow button
            next_icon = self.page.query_selector('span.pagination__nav-icon[aria-label="next"]')

            if not next_icon:
                return False

            # Check if it's disabled
            parent_span = next_icon.evaluate("el => el.parentElement")
            if parent_span:
                classes = self.page.evaluate("el => el.className", next_icon.evaluate_handle("el => el.parentElement"))
                if "pagination__nav-icon-disabled" in classes:
                    return False

            return True

        except Exception as e:
            logger.warning(f"Error checking next page: {str(e)}")
            return False

    def click_next_page(self) -> bool:
        """Click the next page button"""
        try:
            # Find and click the next page link
            next_link = self.page.query_selector('a.pagination__nav-list-link[href*="page="]')

            if next_link:
                next_link.click(force=True)
                logger.info("Clicked next page button")
                time.sleep(3)  # Wait for page to load
                return True
            else:
                logger.warning("Next page link not found")
                return False

        except Exception as e:
            logger.error(f"Error clicking next page: {str(e)}")
            return False

    def save_organization(self, org_data: Dict[str, Any], page_number: int, source_url: str):
        """Save a single organization record with metadata"""
        record = {
            "organisation_name": org_data.get("name", "").strip(),
            "organisation_type": org_data.get("type", "").strip(),
            "location_text": org_data.get("location", "").strip(),
            "page_number": page_number,
            "source_url": source_url,
            "first_seen_at": datetime.now().isoformat(),
            "crawl_run_id": self.crawl_run_id
        }

        # Validate required fields
        if not record["organisation_name"] or not record["organisation_type"]:
            logger.warning(f"Skipping invalid record: {record}")
            return None

        # Save to JSONL
        with open(self.jsonl_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(record, ensure_ascii=False) + '\n')

        # Save to CSV
        fieldnames = [
            "organisation_name", "organisation_type", "location_text",
            "page_number", "source_url", "first_seen_at", "crawl_run_id"
        ]

        file_exists = self.csv_file.exists() and self.csv_file.stat().st_size > 0
        with open(self.csv_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)

        # Update stats
        self.stats["orgs_extracted"] += 1
        org_type = record["organisation_type"].lower()
        self.stats["by_type"][org_type] = self.stats["by_type"].get(org_type, 0) + 1

        return record

    def run(self):
        """Main crawl execution"""
        logger.info("=" * 60)
        logger.info("Starting IELTS Organizations Crawl")
        if self.start_page > 1:
            logger.info(f"Resuming from page {self.start_page}")
        logger.info("=" * 60)

        try:
            # Setup browser
            self.setup_browser()

            current_page = self.start_page
            max_pages = self.pilot_pages if self.pilot_mode else 1577

            while current_page <= max_pages:
                logger.info(f"\n{'=' * 60}")
                logger.info(f"Processing Page {current_page}/{max_pages}")
                logger.info('=' * 60)

                # Extract organizations from current page
                orgs, has_next = self.extract_page_organizations(current_page)

                # Save each organization
                page_url = f"{self.BASE_URL}?page={current_page}" if current_page > 1 else self.BASE_URL
                for org in orgs:
                    self.save_organization(org, current_page, page_url)

                self.stats["pages_processed"] += 1

                # Check if we should continue
                if not has_next:
                    logger.info("No more pages available")
                    break

                if current_page >= max_pages:
                    if self.pilot_mode:
                        logger.info(f"Pilot limit reached ({max_pages} pages)")
                    else:
                        logger.info("All pages processed")
                    break

                # Move to next page
                current_page += 1
                self.polite_delay()

            # Generate canonical output
            logger.info("\nGenerating canonical output...")
            self.generate_canonical()

            # Show summary and preview
            self.show_summary()
            self.show_preview()

        finally:
            self.close_browser()

    def generate_canonical(self):
        """Generate deduplicated and normalized canonical CSV"""
        logger.info("=" * 60)
        logger.info("Generating canonical output...")
        logger.info("=" * 60)

        # Load all organizations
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
            name = name.title()  # Title case

            # Normalize location
            location = org['location_text'].strip()
            location = ' '.join(location.split())

            # Create dedup key
            key = (
                name.lower(),
                org['organisation_type'].lower(),
                location.lower()
            )

            if key not in seen:
                seen.add(key)
                org['organisation_name'] = name
                org['location_text'] = location
                canonical.append(org)

        logger.info(f"After deduplication: {len(canonical)} unique records")

        # Write canonical CSV
        fieldnames = [
            "organisation_name", "organisation_type", "location_text",
            "first_seen_at", "crawl_run_id"
        ]

        with open(self.canonical_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(canonical)

        logger.info(f"Canonical output saved to: {self.canonical_file}")

        # Statistics
        type_stats = {}
        for org in canonical:
            org_type = org['organisation_type'].lower()
            type_stats[org_type] = type_stats.get(org_type, 0) + 1

        logger.info(f"\nCanonical dataset statistics:")
        logger.info(f"  Total unique organizations: {len(canonical)}")
        logger.info(f"\nBy organization type:")
        for org_type, count in sorted(type_stats.items()):
            logger.info(f"  {org_type}: {count}")

    def show_preview(self, limit: int = 15):
        """Show preview of extracted data"""
        logger.info(f"\n{'=' * 80}")
        logger.info(f"PREVIEW: First {limit} organizations")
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
                    logger.info(f"   Type: {org['organisation_type']}")
                    logger.info(f"   Location: {org['location_text']}")
                    logger.info(f"   Page: {org['page_number']}")

    def show_summary(self):
        """Show crawl summary statistics"""
        elapsed = (datetime.now() - self.start_time).total_seconds()

        logger.info("\n" + "=" * 60)
        logger.info("CRAWL SUMMARY")
        logger.info("=" * 60)
        logger.info(f"Run ID: {self.crawl_run_id}")
        logger.info(f"Pages processed: {self.stats['pages_processed']}")
        logger.info(f"Organizations extracted: {self.stats['orgs_extracted']}")
        logger.info(f"Errors: {self.stats['errors']}")
        logger.info(f"Elapsed time: {elapsed / 60:.1f} minutes")
        logger.info(f"\nOrganizations by type:")
        for org_type, count in sorted(self.stats['by_type'].items()):
            logger.info(f"  {org_type}: {count}")

        if self.pilot_mode:
            expected = self.pilot_pages * self.CARDS_PER_PAGE
            logger.info(f"\nExpected ~{expected} organizations ({self.pilot_pages} pages × {self.CARDS_PER_PAGE} cards)")
            if self.stats['orgs_extracted'] > 0:
                logger.info(f"✓ Pilot successful: {self.stats['orgs_extracted']} organizations extracted")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Scrape IELTS accepting organizations')
    parser.add_argument('--pilot', action='store_true', help='Run in pilot mode (first 3 pages)')
    parser.add_argument('--pages', type=int, default=3, help='Number of pages for pilot mode')
    parser.add_argument('--full', action='store_true', help='Run full crawl (all 1577 pages)')
    parser.add_argument('--start-page', type=int, default=1, help='Page number to start from (for resuming)')

    args = parser.parse_args()

    if args.full:
        scraper = IELTSScraper(pilot_mode=False, start_page=args.start_page)
    else:
        scraper = IELTSScraper(pilot_mode=True, pilot_pages=args.pages, start_page=args.start_page)

    scraper.run()


if __name__ == "__main__":
    main()
