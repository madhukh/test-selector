#!/usr/bin/env python3
"""
Merge all batch CSV files into final output
"""

import pandas as pd
import glob
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def merge_batches():
    """Merge all batch CSV files into one final file"""

    output_dir = Path("outputs")
    batch_pattern = str(output_dir / "toefl_di_programs_fy26_batch_*.csv")

    # Find all batch files
    batch_files = sorted(glob.glob(batch_pattern))

    if not batch_files:
        logger.error("No batch files found!")
        logger.info(f"Looking for: {batch_pattern}")
        return

    logger.info(f"Found {len(batch_files)} batch files")

    # Read and concatenate all batches
    dfs = []
    for batch_file in batch_files:
        logger.info(f"Reading: {batch_file}")
        df = pd.read_csv(batch_file)
        dfs.append(df)
        logger.info(f"  Records: {len(df)}")

    # Concatenate
    logger.info("\nMerging all batches...")
    merged_df = pd.concat(dfs, ignore_index=True)

    # Save
    output_file = output_dir / "toefl_di_programs_fy26_with_official.csv"
    merged_df.to_csv(output_file, index=False)

    logger.info(f"\n{'='*80}")
    logger.info(f"MERGE COMPLETE")
    logger.info(f"{'='*80}")
    logger.info(f"Total records: {len(merged_df)}")
    logger.info(f"Output file: {output_file}")

    # Summary statistics
    total = len(merged_df)
    matched = merged_df['official_name_from_ets'].notna().sum()
    match_rate = (matched / total * 100) if total > 0 else 0

    logger.info(f"\nSummary:")
    logger.info(f"  Total records: {total}")
    logger.info(f"  Successful matches: {matched}")
    logger.info(f"  Match rate: {match_rate:.1f}%")
    logger.info(f"  Failed matches: {total - matched}")
    logger.info(f"{'='*80}\n")

if __name__ == "__main__":
    merge_batches()
