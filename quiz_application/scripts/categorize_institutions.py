#!/usr/bin/env python3
"""
Categorize Educational Institutions
====================================
Script to categorize institutions in unique_universities_with_categories.csv
based on predefined priority rules.

Author: TestSelector.com
Date: November 4, 2025
Priority: Accuracy over coverage - prefer "Other/Specialized" for ambiguous cases
"""

import csv
import sys
from pathlib import Path
from typing import Dict, Optional


class InstitutionCategorizer:
    """
    Categorizes educational institutions based on strict priority rules.
    Conservative approach: prefer "Other/Specialized" over incorrect categorization.
    """

    def __init__(self):
        """Initialize categorization rules in priority order."""

        # Priority 1: K-12 Schools (MUST be checked first)
        self.k12_rules = {
            'High School/Secondary': [
                'high school',
                'secondary school',
                'preparatory school',
                'prep school'
            ],
            'Primary/Preparatory': [
                'primary school',
                'elementary school',
                'primary academy'
            ]
        }

        # Priority 2: Community Colleges
        self.community_college_keywords = ['community college']

        # Priority 3: Theological/Religious
        self.theological_keywords = [
            'theological',
            'theology',
            'seminary',
            'divinity',
            'bible college',
            'theology school',
            'divinity school'
        ]

        # Priority 4: Specialized Professional (in order)
        self.specialized_rules = {
            'Agriculture/Veterinary': [
                'agriculture',
                'agricultural',
                'veterinary',
                'animal science'
            ],
            'Art/Design': [
                'art school',
                'art college',
                'art institute',
                'design school',
                'design college',
                'design institute',
                'fashion school',
                'fashion institute',
                'film school',
                'film institute',
                'school of art',
                'school of design',
                'college of art',
                'college of design',
                'school of visual arts',
                'college of visual arts',
                'institute of art',
                'institute of design',
                'academy of art',
                'academy of design'
            ],
            'Aviation/Maritime': [
                'aviation',
                'flight school',
                'flight training',
                'maritime',
                'marine school',
                'naval academy',
                'naval college',
                'aeronautics'
            ],
            'Beauty/Cosmetology': [
                'beauty school',
                'beauty college',
                'cosmetology',
                'hair school',
                'makeup school',
                'esthetics school',
                'aesthetics school'
            ],
            'Business School': [
                'business school',
                'school of business',
                'college of business',
                'business college',
                'school of management',
                'management school'
            ],
            'Culinary/Hospitality': [
                'culinary',
                'chef school',
                'hospitality school',
                'hotel school',
                'tourism school',
                'culinary institute',
                'culinary arts'
            ],
            'Engineering/Technology': [
                'engineering school',
                'engineering college',
                'engineering institute',
                'technology institute',
                'institute of technology',
                'school of engineering',
                'college of engineering'
            ],
            'Language School': [
                'language school',
                'language center',
                'language centre',
                'language institute',
                'language academy'
            ],
            'Law School': [
                'law school',
                'school of law',
                'law college',
                'college of law'
            ],
            'Medical/Health Sciences': [
                'medical school',
                'medical college',
                'medical university',
                'school of medicine',
                'college of medicine',
                'nursing school',
                'nursing college',
                'health sciences',
                'school of nursing',
                'college of nursing'
            ],
            'Music/Performing Arts': [
                'music school',
                'music college',
                'conservatory',
                'performing arts',
                'school of music',
                'college of music',
                'drama school',
                'theatre school',
                'dance school'
            ],
            'Sports/Athletics': [
                'sports school',
                'sports academy',
                'athletic academy',
                'physical education',
                'sport academy',
                'school of sports'
            ],
            'Technical/Vocational': [
                'technical school',
                'technical college',
                'technical institute',
                'technical university',
                'vocational school',
                'vocational college',
                'polytechnic',
                'tafe',
                'vocational training'
            ]
        }

        # Priority 5: General institutions (checked LAST among intentional categories)
        self.general_keywords = {
            'University': ['university'],
            'College': ['college'],
            'Institute': ['institute']
        }

        # Statistics tracking
        self.stats = {category: 0 for category in [
            'High School/Secondary', 'Primary/Preparatory', 'Community College',
            'Theological/Religious', 'Agriculture/Veterinary', 'Art/Design',
            'Aviation/Maritime', 'Beauty/Cosmetology', 'Business School',
            'Culinary/Hospitality', 'Engineering/Technology', 'Language School',
            'Law School', 'Medical/Health Sciences', 'Music/Performing Arts',
            'Sports/Athletics', 'Technical/Vocational', 'University', 'College',
            'Institute', 'Other/Specialized'
        ]}

    def categorize(self, org_name: str) -> str:
        """
        Categorize an institution based on its name.

        Args:
            org_name: The institution name

        Returns:
            Category string
        """
        name_lower = org_name.lower().strip()

        # Priority 1: K-12 Schools (check first!)
        for category, keywords in self.k12_rules.items():
            if any(keyword in name_lower for keyword in keywords):
                return category

        # Priority 2: Community College
        if any(keyword in name_lower for keyword in self.community_college_keywords):
            return 'Community College'

        # Priority 3: Theological/Religious
        if any(keyword in name_lower for keyword in self.theological_keywords):
            return 'Theological/Religious'

        # Priority 4: Specialized Professional (check in order)
        # IMPORTANT: Check these BEFORE general categories
        for category, keywords in self.specialized_rules.items():
            if any(keyword in name_lower for keyword in keywords):
                return category

        # Priority 5: General Institutions
        # Only categorize as general if no specialized match found above
        for category, keywords in self.general_keywords.items():
            if any(keyword in name_lower for keyword in keywords):
                return category

        # Priority 6: Fallback
        return 'Other/Specialized'

    def process_csv(self, input_file: str, output_file: str) -> Dict[str, int]:
        """
        Process the CSV file and categorize all institutions.

        Args:
            input_file: Path to input CSV
            output_file: Path to output CSV

        Returns:
            Statistics dictionary
        """
        print(f"Reading from: {input_file}")
        print(f"Writing to: {output_file}")
        print("-" * 70)

        processed = 0

        with open(input_file, 'r', encoding='utf-8') as f_in:
            reader = csv.DictReader(f_in)
            rows = list(reader)
            total = len(rows)

            # Categorize all rows
            for row in rows:
                org_name = row['org_name']
                category = self.categorize(org_name)
                row['sub_category'] = category
                self.stats[category] += 1
                processed += 1

                # Progress indicator every 2000 records
                if processed % 2000 == 0:
                    print(f"Processed {processed:,} / {total:,} records...")

        # Write categorized data
        with open(output_file, 'w', encoding='utf-8', newline='') as f_out:
            writer = csv.DictWriter(f_out, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        print(f"✅ Completed: {processed:,} records categorized")
        return self.stats

    def print_statistics(self):
        """Print categorization statistics."""
        print("\n" + "=" * 70)
        print("CATEGORIZATION STATISTICS")
        print("=" * 70)

        total = sum(self.stats.values())

        # Group by tier
        k12 = ['High School/Secondary', 'Primary/Preparatory']
        specialized = [
            'Agriculture/Veterinary', 'Art/Design', 'Aviation/Maritime',
            'Beauty/Cosmetology', 'Business School', 'Culinary/Hospitality',
            'Engineering/Technology', 'Language School', 'Law School',
            'Medical/Health Sciences', 'Music/Performing Arts', 'Sports/Athletics',
            'Technical/Vocational'
        ]
        general = ['University', 'College', 'Institute']

        # K-12
        print("\n📚 K-12 INSTITUTIONS:")
        for cat in k12:
            count = self.stats[cat]
            pct = (count / total * 100) if total > 0 else 0
            print(f"  {cat:30} {count:6,} ({pct:5.2f}%)")

        # Community College
        print("\n🏘️  COMMUNITY COLLEGES:")
        count = self.stats['Community College']
        pct = (count / total * 100) if total > 0 else 0
        print(f"  {'Community College':30} {count:6,} ({pct:5.2f}%)")

        # Theological
        print("\n⛪ THEOLOGICAL/RELIGIOUS:")
        count = self.stats['Theological/Religious']
        pct = (count / total * 100) if total > 0 else 0
        print(f"  {'Theological/Religious':30} {count:6,} ({pct:5.2f}%)")

        # Specialized
        print("\n🎯 SPECIALIZED PROFESSIONAL:")
        for cat in sorted(specialized):
            count = self.stats[cat]
            pct = (count / total * 100) if total > 0 else 0
            print(f"  {cat:30} {count:6,} ({pct:5.2f}%)")

        # General
        print("\n🎓 GENERAL INSTITUTIONS:")
        for cat in general:
            count = self.stats[cat]
            pct = (count / total * 100) if total > 0 else 0
            print(f"  {cat:30} {count:6,} ({pct:5.2f}%)")

        # Other
        print("\n❓ UNCATEGORIZED:")
        count = self.stats['Other/Specialized']
        pct = (count / total * 100) if total > 0 else 0
        print(f"  {'Other/Specialized':30} {count:6,} ({pct:5.2f}%)")

        # Total
        print("\n" + "=" * 70)
        print(f"  {'TOTAL':30} {total:6,} (100.00%)")
        print("=" * 70)


def main():
    """Main execution function."""
    # Set up paths
    script_dir = Path(__file__).parent
    project_root = script_dir.parent.parent

    input_file = project_root / 'unique_universities_with_categories.csv'
    output_file = project_root / 'unique_universities_categorized.csv'

    # Check if input file exists
    if not input_file.exists():
        print(f"❌ Error: Input file not found: {input_file}")
        print(f"   Please ensure 'unique_universities_with_categories.csv' exists in project root")
        sys.exit(1)

    print("=" * 70)
    print("INSTITUTION CATEGORIZATION SCRIPT")
    print("=" * 70)
    print(f"Input:  {input_file.name}")
    print(f"Output: {output_file.name}")
    print(f"Strategy: Conservative (prefer Other/Specialized over wrong category)")
    print("=" * 70 + "\n")

    # Create categorizer and process
    categorizer = InstitutionCategorizer()
    categorizer.process_csv(str(input_file), str(output_file))
    categorizer.print_statistics()

    print(f"\n✅ Output saved to: {output_file}")
    print(f"✅ Ready for import into PostgreSQL database")


if __name__ == '__main__':
    main()
