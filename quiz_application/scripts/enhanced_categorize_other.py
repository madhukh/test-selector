#!/usr/bin/env python3
"""
Enhanced Categorization for "Other/Specialized" Institutions
=============================================================
Uses enhanced pattern matching to re-categorize institutions that were
marked as "Other/Specialized" in the initial categorization.

Uses ONLY the existing 21 categories - no new categories created.

Author: TestSelector.com
Date: November 4, 2025
"""

import csv
import re
from pathlib import Path
from typing import Dict, Optional


class EnhancedCategorizer:
    """
    Enhanced categorizer with detailed pattern matching for ambiguous cases.
    """

    def __init__(self):
        """Initialize enhanced categorization rules."""

        # Enhanced K-12 patterns (more comprehensive)
        self.k12_patterns = {
            'High School/Secondary': [
                # Existing
                'high school', 'secondary school', 'preparatory school', 'prep school',
                # New - International schools (K-12)
                'international school', 'international private school',
                'american school', 'british school', 'canadian school',
                'international baccalaureate', ' ib school', 'ib world school',
                # New - Private schools (if grade indicators present)
                'private school', 'independent school', 'boarding school',
                # New - Grade level indicators
                'grades 9-12', 'grades 10-12', 'grades 7-12', 'k-12 school',
                # New - Religious K-12 schools
                'catholic school', 'christian school', 'islamic school', 'jewish school',
                'quaker school', 'episcopal school', 'lutheran school'
            ],
            'Primary/Preparatory': [
                'primary school', 'elementary school', 'primary academy',
                'kindergarten', 'pre-k', 'preschool', 'early childhood',
                'junior school', 'lower school'
            ]
        }

        # Enhanced specialized patterns
        self.enhanced_specialized = {
            'Art/Design': [
                # Existing
                'art school', 'art college', 'art institute', 'design school',
                'design college', 'design institute', 'fashion school',
                # New - Architecture
                'school of architecture', 'architecture school', 'college of architecture',
                'institute of architecture', 'architecture institute',
                'architectural school', 'arkitektur', 'architektur',
                # New - Visual/Creative arts
                'visual arts', 'fine arts', 'creative arts', 'graphic design',
                'film school', 'animation', 'photography school'
            ],
            'Language School': [
                # Enhanced language patterns
                'language school', 'language center', 'language centre',
                'language institute', 'language academy', 'language training',
                'english school', 'esl school', 'efl school', 'tesol',
                'language learning', 'lingua', 'idiomas', 'langues',
                'sprachschule', 'language courses'
            ],
            'Business School': [
                'business school', 'school of business', 'college of business',
                'business college', 'school of management', 'management school',
                'business academy', 'business institute', 'mba school',
                'executive education', 'business administration'
            ],
            'Medical/Health Sciences': [
                'medical school', 'medical college', 'medical university',
                'school of medicine', 'college of medicine', 'nursing school',
                'nursing college', 'health sciences', 'school of nursing',
                'college of nursing', 'medical institute', 'healthcare',
                'school of pharmacy', 'dental school'
            ],
            'Law School': [
                'law school', 'school of law', 'law college', 'college of law',
                'faculty of law', 'law institute', 'legal studies'
            ],
            'Technical/Vocational': [
                'technical school', 'technical college', 'technical institute',
                'technical university', 'vocational school', 'vocational college',
                'polytechnic', 'tafe', 'vocational training', 'trade school',
                'career college', 'technical training'
            ],
            'Theological/Religious': [
                'theological', 'theology', 'seminary', 'divinity',
                'bible college', 'theology school', 'divinity school',
                'religious studies', 'faith-based', 'pastoral'
            ],
            'Engineering/Technology': [
                'engineering school', 'engineering college', 'engineering institute',
                'technology institute', 'institute of technology', 'school of engineering',
                'college of engineering', 'technical university of',
                'technological university', 'technological institute'
            ]
        }

        # Organizations/Companies that should stay "Other/Specialized"
        self.stay_other_patterns = [
            'inc', 'llc', 'ltd', 'limited', 'corporation', 'corp',
            'company', 'enterprises', 'group', 'organization',
            'foundation', 'association', 'society', 'network',
            'consulting', 'services', 'solutions', 'holdings'
        ]

        # Statistics
        self.stats = {
            'total_other': 0,
            'recategorized': 0,
            'still_other': 0
        }

        self.category_changes = {}

    def is_likely_company(self, org_name: str) -> bool:
        """Check if institution name suggests it's a company/organization."""
        name_lower = org_name.lower()

        # Check for company indicators
        for pattern in self.stay_other_patterns:
            if pattern in name_lower:
                return True

        return False

    def enhanced_categorize(self, org_name: str) -> Optional[str]:
        """
        Apply enhanced categorization rules.

        Returns:
            New category name or None if should stay "Other/Specialized"
        """
        name_lower = org_name.lower().strip()

        # First check if it's likely a company - keep as Other/Specialized
        if self.is_likely_company(org_name):
            return None

        # Priority 1: K-12 Schools (check with enhanced patterns)
        for category, patterns in self.k12_patterns.items():
            if any(pattern in name_lower for pattern in patterns):
                return category

        # Priority 2: Enhanced Specialized patterns
        for category, patterns in self.enhanced_specialized.items():
            if any(pattern in name_lower for pattern in patterns):
                return category

        # If no match, keep as Other/Specialized
        return None

    def process_csv(self, input_file: str, output_file: str):
        """Process CSV and re-categorize Other/Specialized institutions."""

        print(f"Reading: {input_file}")
        print("-" * 70)

        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        # Filter for Other/Specialized
        other_rows = [r for r in rows if r['sub_category'] == 'Other/Specialized']
        self.stats['total_other'] = len(other_rows)

        print(f"Found {len(other_rows):,} 'Other/Specialized' institutions")
        print("Applying enhanced pattern matching...")
        print("-" * 70)

        # Re-categorize
        for row in other_rows:
            org_name = row['org_name']
            new_category = self.enhanced_categorize(org_name)

            if new_category:
                row['sub_category'] = new_category
                self.stats['recategorized'] += 1
                self.category_changes[new_category] = self.category_changes.get(new_category, 0) + 1
            else:
                self.stats['still_other'] += 1

        # Write updated CSV
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        print(f"✅ Completed: {len(rows):,} records processed")
        print(f"✅ Output saved to: {output_file}")

    def print_statistics(self):
        """Print re-categorization statistics."""
        print("\n" + "=" * 70)
        print("ENHANCED CATEGORIZATION RESULTS")
        print("=" * 70)

        print(f"\n📊 OVERVIEW:")
        print(f"  Original 'Other/Specialized':  {self.stats['total_other']:,}")
        print(f"  Re-categorized:                {self.stats['recategorized']:,} ({self.stats['recategorized']/self.stats['total_other']*100:.1f}%)")
        print(f"  Still 'Other/Specialized':     {self.stats['still_other']:,} ({self.stats['still_other']/self.stats['total_other']*100:.1f}%)")

        if self.category_changes:
            print(f"\n📈 NEW CATEGORIZATIONS:")
            print("-" * 70)
            for category, count in sorted(self.category_changes.items(), key=lambda x: x[1], reverse=True):
                pct = (count / self.stats['total_other']) * 100
                print(f"  {category:30} {count:5,} ({pct:5.2f}%)")

        print("\n" + "=" * 70)
        print(f"✅ {self.stats['still_other']:,} institutions remain for web search")
        print("=" * 70)


def main():
    """Main execution."""

    print("=" * 70)
    print("ENHANCED CATEGORIZATION - 'OTHER/SPECIALIZED' REFINEMENT")
    print("=" * 70)
    print("Strategy: Enhanced pattern matching using existing 21 categories")
    print("=" * 70 + "\n")

    # Set up paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent.parent

    input_file = project_root / 'unique_universities_categorized.csv'
    output_file = project_root / 'unique_universities_enhanced.csv'

    if not input_file.exists():
        print(f"❌ Error: {input_file} not found")
        return

    # Process
    categorizer = EnhancedCategorizer()
    categorizer.process_csv(str(input_file), str(output_file))
    categorizer.print_statistics()

    print(f"\n✅ Enhanced categorization complete!")
    print(f"✅ Next step: Web search {categorizer.stats['still_other']:,} remaining institutions")


if __name__ == '__main__':
    main()
