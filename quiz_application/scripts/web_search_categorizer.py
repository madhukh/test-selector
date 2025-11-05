#!/usr/bin/env python3
"""
Web Search-Based Institution Categorizer
=========================================
Uses web search to accurately categorize institutions that were marked as
"Other/Specialized" in the initial rule-based categorization.

Strategy:
1. Search for institution + country
2. Analyze search results to determine institution type
3. Re-categorize based on findings
4. Process in batches to manage API rate limits

Author: TestSelector.com
Date: November 4, 2025
"""

import csv
import json
import time
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class WebSearchCategorizer:
    """
    Categorizes institutions using web search results.
    """

    def __init__(self):
        """Initialize category keywords for search result analysis."""

        # Category detection keywords from search results
        self.category_keywords = {
            'High School/Secondary': [
                'high school', 'secondary school', 'grades 9-12', 'grades 10-12',
                'preparatory school', 'prep school', 'senior school',
                'secondary education', '9th grade', '10th grade', '11th grade', '12th grade'
            ],
            'Primary/Preparatory': [
                'primary school', 'elementary school', 'grades k-8', 'kindergarten',
                'primary education', 'junior school', 'lower school',
                'early childhood', 'ages 5-11', 'ages 4-11'
            ],
            'International School': [
                'international school', 'international baccalaureate', 'ib program',
                'ib world school', 'expatriate school', 'american school',
                'british school', 'international curriculum'
            ],
            'Private School': [
                'private school', 'independent school', 'boarding school',
                'day school', 'private education', 'independent education'
            ],
            'Language School': [
                'language school', 'language center', 'esl school', 'english school',
                'language training', 'language courses', 'language institute',
                'teach english', 'learn english', 'language academy'
            ],
            'Training Center': [
                'training center', 'training centre', 'professional training',
                'certification program', 'skills training', 'vocational training',
                'career training', 'corporate training'
            ],
            'Business School': [
                'business school', 'mba program', 'school of management',
                'business education', 'graduate business', 'executive education'
            ],
            'Art/Design': [
                'art school', 'design school', 'fine arts', 'graphic design',
                'fashion school', 'visual arts', 'creative arts', 'art academy'
            ],
            'Technical/Vocational': [
                'technical college', 'vocational school', 'polytechnic',
                'technical training', 'vocational education', 'trade school',
                'technical institute'
            ],
            'Theological/Religious': [
                'religious school', 'catholic school', 'christian school',
                'islamic school', 'seminary', 'theology', 'religious education',
                'faith-based'
            ],
            'Medical/Health Sciences': [
                'medical school', 'nursing school', 'health sciences',
                'medical education', 'healthcare training', 'medical college'
            ],
            'Graduate School': [
                'graduate school', 'postgraduate', 'masters program',
                'doctoral program', 'phd program', 'graduate education'
            ]
        }

        self.stats = {
            'searched': 0,
            'categorized': 0,
            'failed': 0,
            'rate_limited': 0
        }

        self.category_counts = {}

    def analyze_search_results(self, search_results: str, org_name: str, country: str) -> Optional[str]:
        """
        Analyze search results to determine institution category.

        Args:
            search_results: Text from search results
            org_name: Institution name
            country: Country

        Returns:
            Category name or None if uncertain
        """
        results_lower = search_results.lower()
        org_lower = org_name.lower()

        # Score each category based on keyword matches
        scores = {}

        for category, keywords in self.category_keywords.items():
            score = 0
            for keyword in keywords:
                # Count occurrences of keyword
                count = results_lower.count(keyword)
                # Give more weight to exact matches in titles/descriptions
                score += count

            if score > 0:
                scores[category] = score

        # If no matches, return None
        if not scores:
            return None

        # Get category with highest score
        best_category = max(scores.items(), key=lambda x: x[1])

        # Require minimum confidence (at least 2 keyword matches)
        if best_category[1] >= 2:
            return best_category[0]

        return None

    def search_institution(self, org_name: str, country: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Search for an institution and determine its category.

        Args:
            org_name: Institution name
            country: Country

        Returns:
            Tuple of (success, category, search_text)
        """
        # For this prototype, we'll return a placeholder
        # In actual implementation, this would use the WebSearch tool
        return False, None, None

    def process_batch(self, institutions: List[Dict], batch_num: int, batch_size: int) -> List[Dict]:
        """
        Process a batch of institutions.

        Args:
            institutions: List of institution records
            batch_num: Batch number
            batch_size: Size of batch

        Returns:
            Updated list of institutions
        """
        print(f"\nProcessing Batch {batch_num} ({len(institutions)} institutions)")
        print("-" * 70)

        updated = []

        for i, inst in enumerate(institutions, 1):
            org_name = inst['org_name']
            country = inst['country']

            # This is a placeholder - actual implementation would use WebSearch
            # For now, we'll just keep them as Other/Specialized

            print(f"  [{i}/{len(institutions)}] {org_name[:50]:50} | {country:20}", end='')

            # Simulate search (in real implementation, use WebSearch tool here)
            success = False
            new_category = None

            if success:
                inst['sub_category'] = new_category
                self.stats['categorized'] += 1
                print(f" → {new_category}")
            else:
                self.stats['failed'] += 1
                print(f" → No match")

            updated.append(inst)
            self.stats['searched'] += 1

            # Rate limiting
            time.sleep(0.5)

        return updated

    def print_stats(self):
        """Print processing statistics."""
        print("\n" + "=" * 70)
        print("PROCESSING STATISTICS")
        print("=" * 70)
        print(f"  Searched:     {self.stats['searched']:,}")
        print(f"  Categorized:  {self.stats['categorized']:,}")
        print(f"  Failed:       {self.stats['failed']:,}")
        print(f"  Rate Limited: {self.stats['rate_limited']:,}")

        if self.category_counts:
            print("\nNew Categorizations:")
            for cat, count in sorted(self.category_counts.items(), key=lambda x: x[1], reverse=True):
                print(f"  {cat:30} {count:4}")


def main():
    """Main execution function."""

    print("=" * 70)
    print("WEB SEARCH-BASED CATEGORIZATION")
    print("=" * 70)
    print("\n⚠️  NOTE: This is a prototype script.")
    print("   Full implementation requires integration with Claude's WebSearch tool")
    print("   during a live conversation.")
    print("\n   To use this script:")
    print("   1. Run it during a conversation with Claude")
    print("   2. Claude will use the WebSearch tool for each institution")
    print("   3. Results will be analyzed and categorized automatically")
    print("\n" + "=" * 70)

    # Read current categorized data
    project_root = Path(__file__).parent.parent.parent
    input_file = project_root / 'unique_universities_categorized.csv'

    if not input_file.exists():
        print(f"❌ Error: {input_file} not found")
        sys.exit(1)

    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    # Filter for Other/Specialized
    other_specialized = [row for row in data if row['sub_category'] == 'Other/Specialized']

    print(f"\n📊 Data loaded:")
    print(f"   Total institutions: {len(data):,}")
    print(f"   Other/Specialized:  {len(other_specialized):,}")
    print("\n" + "=" * 70)


if __name__ == '__main__':
    main()
