#!/usr/bin/env python3
"""
Retry Failed TOEFL Records Script
Processes toefl_failed.csv and attempts to scrape them again
Successful records are appended to toefl_institutions.csv
Remaining failures stay in toefl_failed.csv
"""

import pandas as pd
import logging
from pathlib import Path
from datetime import datetime
from ets_scraper import ETSInstitutionScraper

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('outputs/logs/toefl_retry.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def main():
    """Main retry execution"""
    logger.info("="*80)
    logger.info("TOEFL FAILED RECORDS RETRY")
    logger.info("="*80)

    # File paths
    failed_csv = Path("outputs/toefl_failed.csv")
    institutions_csv = Path("outputs/toefl_institutions.csv")

    if not failed_csv.exists():
        logger.error(f"Failed records file not found: {failed_csv}")
        return

    # Load failed records
    logger.info(f"Loading failed records from {failed_csv}")
    df_failed = pd.read_csv(failed_csv)
    total_failed = len(df_failed)
    logger.info(f"Found {total_failed} failed records to retry")

    # Initialize scraper
    logger.info("\nInitializing ETS scraper...")
    scraper = ETSInstitutionScraper(
        data_file="",  # Not needed for direct processing
        output_dir="outputs"
    )

    try:
        # Setup browser
        scraper.setup_browser()
        scraper.analyze_page_structure()

        # Process failed records
        logger.info(f"\nProcessing {total_failed} failed records...")
        logger.info("Estimated time: {:.1f} minutes".format(total_failed * 7.5 / 60))

        successes = []
        still_failed = []

        for idx, row in df_failed.iterrows():
            di_code = row.get('DI Code', '')
            org_name = row.get('Organization Name', '')
            country = row.get('Country', '')

            logger.info(f"\n{'='*60}")
            logger.info(f"Processing {idx + 1}/{total_failed}: {org_name} ({di_code})")
            logger.info(f"{'='*60}")

            # Try scraping again
            official_name, confirmed_di = scraper.scrape_institution(di_code, org_name, country)

            # Update row
            result_row = row.to_dict()
            result_row['official_name_from_ets'] = official_name if official_name else ""
            result_row['confirmed_di_code_from_ets'] = confirmed_di if confirmed_di else ""

            # Categorize as success or failure
            if official_name and confirmed_di:
                successes.append(result_row)
                logger.info(f"✓ SUCCESS: Found {official_name}")
            else:
                still_failed.append(result_row)
                logger.warning(f"✗ FAILED: Still no match for {di_code}")

        # Summary
        success_count = len(successes)
        still_failed_count = len(still_failed)
        success_rate = (success_count / total_failed * 100) if total_failed > 0 else 0

        logger.info("\n" + "="*80)
        logger.info("RETRY SUMMARY")
        logger.info("="*80)
        logger.info(f"Total records retried: {total_failed}")
        logger.info(f"New successes: {success_count} ({success_rate:.1f}%)")
        logger.info(f"Still failed: {still_failed_count} ({100-success_rate:.1f}%)")
        logger.info("="*80)

        # Save successful records - APPEND to institutions file
        if successes:
            df_successes = pd.DataFrame(successes)

            # Load existing institutions
            if institutions_csv.exists():
                df_existing = pd.read_csv(institutions_csv)
                logger.info(f"\nLoaded {len(df_existing)} existing successful records")

                # Append new successes
                df_combined = pd.concat([df_existing, df_successes], ignore_index=True)

                # Remove duplicates by DI Code (keep first occurrence)
                original_count = len(df_combined)
                df_combined = df_combined.drop_duplicates(subset=['DI Code'], keep='first')
                duplicates_removed = original_count - len(df_combined)

                if duplicates_removed > 0:
                    logger.info(f"Removed {duplicates_removed} duplicate records")

                # Save combined file
                df_combined.to_csv(institutions_csv, index=False)
                logger.info(f"✓ Updated {institutions_csv}")
                logger.info(f"  Total institutions: {len(df_combined)} records")
            else:
                # No existing file, create new
                df_successes.to_csv(institutions_csv, index=False)
                logger.info(f"✓ Created {institutions_csv} with {len(df_successes)} records")
        else:
            logger.info("\nNo new successes to add to institutions file")

        # Save still-failed records - OVERWRITE failed file
        if still_failed:
            df_still_failed = pd.DataFrame(still_failed)
            df_still_failed.to_csv(failed_csv, index=False)
            logger.info(f"\n✓ Updated {failed_csv}")
            logger.info(f"  Remaining failures: {len(df_still_failed)} records")
        else:
            # All records succeeded - remove failed file
            failed_csv.unlink()
            logger.info(f"\n✓ All records succeeded! Deleted {failed_csv}")

        # Show sample of new successes
        if successes:
            logger.info("\n" + "="*80)
            logger.info("SAMPLE OF NEW SUCCESSES (first 10):")
            logger.info("="*80)
            df_sample = pd.DataFrame(successes).head(10)
            logger.info(df_sample[['DI Code', 'Organization Name', 'official_name_from_ets']].to_string(index=False))

        logger.info("\n" + "="*80)
        logger.info("RETRY COMPLETE!")
        logger.info("="*80)

    finally:
        # Always close browser
        logger.info("\nCleaning up...")
        scraper.close_browser()


if __name__ == "__main__":
    main()
