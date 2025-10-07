#!/usr/bin/env python3
"""
ETS TOEFL Institution Data Scraper using Playwright
Scrapes official institution names and DI codes from ETS website
"""

import pandas as pd
import json
import time
import random
import logging
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('outputs/logs/ets_scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class ETSInstitutionScraper:
    """Scraper for ETS TOEFL institution lookup"""

    def __init__(self, data_file: str, output_dir: str = "outputs"):
        self.data_file = data_file
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir = self.output_dir / "logs"
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        self.ets_url = "https://www.ets.org/india/toefl-destinations-search-institutions-accepting-toefl-scores.html"
        self.max_retries = 3
        self.min_delay = 2
        self.max_delay = 4

        # Browser instances
        self.playwright = None
        self.browser = None
        self.page = None

        # Page structure
        self.page_structure = {}

    def load_data(self) -> pd.DataFrame:
        """Load TOEFL DI Programs data from Excel"""
        logger.info(f"Loading data from {self.data_file}")

        # Handle the space in filename
        df = pd.read_excel(self.data_file)
        logger.info(f"Loaded {len(df)} records")

        # Ensure required columns exist
        required_cols = ['DI Code', 'Organization Name', 'Country']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            logger.error(f"Missing columns: {missing_cols}")
            logger.info(f"Available columns: {df.columns.tolist()}")
            raise ValueError(f"Missing required columns: {missing_cols}")

        return df

    def save_page_structure(self, structure: Dict):
        """Save analyzed page structure to JSON"""
        structure_file = self.logs_dir / "ets_page_structure.json"
        with open(structure_file, 'w') as f:
            json.dump(structure, f, indent=2)
        logger.info(f"Saved page structure to {structure_file}")

    def setup_browser(self):
        """Initialize browser"""
        if not self.playwright:
            logger.info("Initializing browser...")
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=True)
            self.page = self.browser.new_page()
            logger.info("Browser initialized")

    def close_browser(self):
        """Close browser"""
        if self.page:
            self.page.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        logger.info("Browser closed")

    def analyze_page_structure(self):
        """Analyze ETS page structure using actual selectors"""
        logger.info("Analyzing ETS page structure...")

        self.page_structure = {
            "analyzed_at": datetime.now().isoformat(),
            "url": self.ets_url,
            "method": "manual_inspection",
            "elements": {
                "search_input": {
                    "selector": "#tofelSearchInput",
                    "type": "input",
                    "description": "Main search input field"
                },
                "search_button": {
                    "selector": "#tofelSearchButton",
                    "type": "button",
                    "description": "Search button"
                },
                "accordion_button": {
                    "selector": ".accordion-button",
                    "type": "button",
                    "description": "Result accordion button with institution name"
                },
                "accordion_body": {
                    "selector": ".accordion-collapse .accordion-body",
                    "type": "div",
                    "description": "Accordion body with DI code"
                }
            }
        }

        self.save_page_structure(self.page_structure)
        return self.page_structure

    def search_and_extract(self, search_term: str) -> Optional[Dict[str, str]]:
        """
        Search ETS by DI code or institution name and extract results

        Returns: Dict with official_name_from_ets and confirmed_di_code_from_ets
        """
        try:
            logger.info(f"Searching for: {search_term}")

            # Navigate to page if needed
            if self.page.url != self.ets_url:
                self.page.goto(self.ets_url, wait_until="networkidle", timeout=30000)
                time.sleep(2)

                # Dismiss cookie consent if present
                try:
                    accept_button = self.page.wait_for_selector("#onetrust-accept-btn-handler", timeout=5000)
                    if accept_button:
                        accept_button.click()
                        time.sleep(1)
                        logger.info("Dismissed cookie consent")
                except:
                    logger.info("No cookie consent found or already dismissed")

            # Clear and fill search input
            search_input = self.page.wait_for_selector("#tofelSearchInput", timeout=10000)
            search_input.click(force=True)
            search_input.fill("")
            time.sleep(0.5)
            search_input.type(search_term, delay=100)
            logger.info(f"Entered search term: {search_term}")

            # Click search button
            search_button = self.page.wait_for_selector("#tofelSearchButton", timeout=5000)
            search_button.click(force=True)
            logger.info("Clicked search button")

            # Wait for results
            time.sleep(3)

            # Check if accordion button exists (result found)
            accordion_buttons = self.page.query_selector_all(".accordion-button")

            if not accordion_buttons:
                logger.warning("No results found")
                return None

            # Get first result
            first_button = accordion_buttons[0]

            # Extract institution name from accordion button
            button_html = first_button.inner_html()

            # Extract institution name (text before <small> tag)
            name_match = re.search(r'<span>([^<]+)', button_html)
            institution_name = name_match.group(1).strip() if name_match else None

            # Extract location from small tag
            location_match = re.search(r'<small>([^<]+)</small>', button_html)
            location = location_match.group(1).strip() if location_match else None

            logger.info(f"Found institution: {institution_name} ({location})")

            # Click to expand accordion
            first_button.click(force=True)
            time.sleep(2)

            # Extract DI code from accordion body
            accordion_body = self.page.wait_for_selector(".accordion-collapse.show .accordion-body", timeout=5000)
            body_text = accordion_body.inner_text()

            # Extract DI code
            di_match = re.search(r'DI Code:\s*(\d+)', body_text)
            di_code = di_match.group(1) if di_match else None

            logger.info(f"Extracted DI Code: {di_code}")

            # Decode HTML entities in institution name
            if institution_name:
                institution_name = institution_name.replace('&amp;', '&').replace('&nbsp;', ' ')

            return {
                "official_name_from_ets": institution_name,
                "confirmed_di_code_from_ets": di_code,
                "location_from_ets": location
            }

        except PlaywrightTimeout as e:
            logger.error(f"Timeout while searching: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error during search and extract: {str(e)}")
            return None

    def scrape_institution(self, di_code: str, org_name: str, country: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Scrape institution data with retry logic

        Returns: (official_name_from_ets, confirmed_di_code_from_ets)
        """
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.info(f"Attempt {attempt}/{self.max_retries} for DI Code: {di_code}")

                # Try searching by DI code first
                result = self.search_and_extract(di_code)

                # If no result, retry with organization name
                if not result or not result.get("official_name_from_ets"):
                    logger.info(f"No result by DI code, trying by organization name...")
                    result = self.search_and_extract(org_name)

                # If still no result, try with just first word of org name (sometimes works better)
                if not result or not result.get("official_name_from_ets"):
                    first_word = org_name.split()[0] if org_name else ""
                    if first_word and len(first_word) > 3:
                        logger.info(f"Trying with first word: {first_word}")
                        result = self.search_and_extract(first_word)

                # Rate limiting
                delay = random.uniform(self.min_delay, self.max_delay)
                logger.info(f"Waiting {delay:.2f} seconds before next request...")
                time.sleep(delay)

                if result and result.get("official_name_from_ets"):
                    logger.info(f"Success: Found {result['official_name_from_ets']}")
                    return result["official_name_from_ets"], result["confirmed_di_code_from_ets"]

            except Exception as e:
                logger.error(f"Error on attempt {attempt}: {str(e)}")
                if attempt < self.max_retries:
                    wait_time = random.uniform(5, 10)
                    logger.info(f"Retrying in {wait_time:.2f} seconds...")
                    time.sleep(wait_time)

        logger.warning(f"Failed to scrape data for DI Code: {di_code} after {self.max_retries} attempts")
        return None, None

    def process_batch(self, df: pd.DataFrame, limit: Optional[int] = None) -> pd.DataFrame:
        """Process a batch of records"""
        if limit:
            df = df.head(limit)
            logger.info(f"Processing pilot batch of {limit} records")

        results = []

        for idx, row in df.iterrows():
            di_code = row.get('DI Code', '')
            org_name = row.get('Organization Name', '')
            country = row.get('Country', '')

            logger.info(f"\n{'='*60}")
            logger.info(f"Processing {idx + 1}/{len(df)}: {org_name} ({di_code})")
            logger.info(f"{'='*60}")

            official_name, confirmed_di = self.scrape_institution(di_code, org_name, country)

            result_row = row.to_dict()
            result_row['official_name_from_ets'] = official_name
            result_row['confirmed_di_code_from_ets'] = confirmed_di
            results.append(result_row)

        return pd.DataFrame(results)

    def save_results(self, df: pd.DataFrame, filename: str):
        """Save results to CSV"""
        output_file = self.output_dir / filename
        df.to_csv(output_file, index=False)
        logger.info(f"Saved results to {output_file}")
        return output_file

    def display_results_table(self, df: pd.DataFrame):
        """Display results in a formatted table"""
        print("\n" + "="*100)
        print("SCRAPED MAPPING TABLE")
        print("="*100)

        display_cols = [
            'DI Code',
            'Organization Name',
            'Country',
            'official_name_from_ets',
            'confirmed_di_code_from_ets'
        ]

        # Only show columns that exist
        display_cols = [col for col in display_cols if col in df.columns]

        print(df[display_cols].to_string(index=False))
        print("="*100)

        # Summary statistics
        total = len(df)
        matched = df['official_name_from_ets'].notna().sum()
        match_rate = (matched / total * 100) if total > 0 else 0

        print(f"\nSummary:")
        print(f"  Total records: {total}")
        print(f"  Successful matches: {matched}")
        print(f"  Match rate: {match_rate:.1f}%")
        print(f"  Failed matches: {total - matched}")
        print("="*100 + "\n")


def main(batch_num=None):
    """Main execution function

    Args:
        batch_num: Batch number to run (1-15), 'pilot', or None for pilot
                  Each batch = 1000 records (~2-2.5 hours)
                  Batch 16 = remaining 147 records (~20 minutes)
    """
    # Initialize scraper
    scraper = ETSInstitutionScraper(
        data_file="data/TOEFL DI Programs FY26.xlsx",
        output_dir="outputs"
    )

    try:
        # Step 1: Setup browser
        logger.info("Step 1: Setting up browser...")
        scraper.setup_browser()

        # Step 2: Analyze page structure
        logger.info("\nStep 2: Analyzing ETS page structure...")
        scraper.analyze_page_structure()

        # Step 3: Load data
        logger.info("\nStep 3: Loading TOEFL DI Programs data...")
        df = scraper.load_data()
        total_records = len(df)

        # Step 4: Determine batch parameters
        if batch_num == 'pilot' or batch_num is None:
            # Pilot run - 10 records
            start_idx = 0
            end_idx = 10
            batch_df = df.iloc[start_idx:end_idx]
            output_filename = "toefl_di_programs_fy26_pilot.csv"
            logger.info("\nStep 4: Running PILOT batch (10 records)...")
            logger.info("Estimated time: ~1-2 minutes")
        else:
            # Production batches - 1000 records each
            batch_size = 1000
            batch_num = int(batch_num)

            if batch_num < 1 or batch_num > 16:
                logger.error(f"Invalid batch number: {batch_num}. Must be 1-16.")
                return

            start_idx = (batch_num - 1) * batch_size
            end_idx = min(start_idx + batch_size, total_records)
            batch_df = df.iloc[start_idx:end_idx]
            batch_records = len(batch_df)

            output_filename = f"toefl_di_programs_fy26_batch_{batch_num:02d}.csv"

            # Calculate estimated time
            avg_seconds_per_record = 7.5
            estimated_seconds = batch_records * avg_seconds_per_record
            estimated_hours = estimated_seconds / 3600
            estimated_minutes = (estimated_seconds % 3600) / 60

            logger.info(f"\nStep 4: Running BATCH {batch_num}/16...")
            logger.info(f"Records: {start_idx + 1} to {end_idx} ({batch_records} records)")
            logger.info(f"Estimated time: {estimated_hours:.0f}h {estimated_minutes:.0f}m")

        # Step 5: Process batch
        logger.info(f"\nProcessing {len(batch_df)} records...")
        results = scraper.process_batch(batch_df, limit=None)

        # Step 6: Save results
        logger.info("\nSaving results...")
        output_file = scraper.save_results(results, output_filename)

        # Step 7: Display results
        logger.info("\nDisplaying results...")
        scraper.display_results_table(results)

        logger.info(f"\nResults saved to: {output_file}")
        logger.info("\nBatch complete!")

        # Instructions
        if batch_num == 'pilot' or batch_num is None:
            print("\n" + "="*100)
            print("BATCHED PROCESSING PLAN (15,147 total records):")
            print("="*100)
            print("Batch  | Records      | Time Est.  | Command")
            print("-------|--------------|------------|--------------------------------------------------")
            print("Pilot  | 1-10         | ~2 min     | python3 stagehand-workflow/ets_scraper.py")
            for i in range(1, 16):
                start = (i-1) * 1000 + 1
                end = min(i * 1000, 15147)
                count = end - start + 1
                hrs = (count * 7.5) / 3600
                mins = ((count * 7.5) % 3600) / 60
                print(f"Batch {i:2d} | {start:5d}-{end:5d} | {hrs:.0f}h {mins:2.0f}m    | python3 stagehand-workflow/ets_scraper.py --batch {i}")
            print(f"Batch 16 | 15001-15147  | 0h 20m     | python3 stagehand-workflow/ets_scraper.py --batch 16")
            print("="*100)
            print("\nTO MERGE ALL BATCHES:")
            print("  python3 stagehand-workflow/merge_batches.py")
            print("  Output: outputs/toefl_di_programs_fy26_with_official.csv")
            print("="*100)

    finally:
        # Always close browser
        logger.info("\nCleaning up...")
        scraper.close_browser()


if __name__ == "__main__":
    import sys

    # Parse batch number from command line
    batch_num = None
    for i, arg in enumerate(sys.argv):
        if arg in ["--batch", "-b"] and i + 1 < len(sys.argv):
            batch_num = sys.argv[i + 1]
            break

    main(batch_num=batch_num)
