#!/usr/bin/env python3
"""
Import unique_universities.csv into PostgreSQL
Populates organizations and org_test_acceptance tables
"""

import csv
import psycopg2
from psycopg2.extras import execute_batch
import sys
from datetime import datetime

# Database connection parameters
DB_CONFIG = {
    'dbname': 'testselector_db',
    'user': 'testselector',
    'password': 'your_secure_password',  # TODO: Update this
    'host': 'localhost',
    'port': 5432
}

# Country code mapping (expand this as needed)
COUNTRY_CODE_MAP = {
    'united states': 'USA',
    'united kingdom': 'GBR',
    'canada': 'CAN',
    'australia': 'AUS',
    'new zealand': 'NZL',
    'germany': 'DEU',
    'france': 'FRA',
    'spain': 'ESP',
    'italy': 'ITA',
    'japan': 'JPN',
    'china': 'CHN',
    'india': 'IND',
    'singapore': 'SGP',
    'ireland': 'IRL',
    'netherlands': 'NLD',
    # Add more as needed
}

def get_country_code(country_name):
    """Convert country name to ISO code"""
    country_lower = country_name.lower().strip()
    return COUNTRY_CODE_MAP.get(country_lower, country_lower[:3].upper())

def normalize_name(name):
    """Create normalized name for matching"""
    return name.lower().strip()

def import_data(csv_file_path):
    """Import universities from CSV to PostgreSQL"""
    
    print("=" * 70)
    print("IMPORTING UNIVERSITIES TO POSTGRESQL")
    print("=" * 70)
    
    # Connect to database
    print("\n📡 Connecting to PostgreSQL...")
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        print("✅ Connected successfully!")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        sys.exit(1)
    
    # Get test IDs (should be seeded in schema)
    print("\n🔍 Fetching test IDs...")
    cur.execute("SELECT id, name FROM tests WHERE name IN ('TOEFL', 'IELTS', 'PTE', 'Duolingo')")
    test_ids = {row[1]: row[0] for row in cur.fetchall()}
    print(f"   Found tests: {test_ids}")
    
    if len(test_ids) != 4:
        print("❌ ERROR: Not all tests found in database. Run schema first!")
        sys.exit(1)
    
    # Read CSV
    print(f"\n📖 Reading CSV file: {csv_file_path}")
    universities = []
    with open(csv_file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            universities.append(row)
    print(f"   Loaded {len(universities):,} records")
    
    # Import organizations
    print("\n📥 Importing organizations...")
    org_batch = []
    for univ in universities:
        org_batch.append((
            univ['org_name'],  # canonical_name
            univ['org_name'],  # display_name
            normalize_name(univ['org_name']),  # normalized_name
            'university',  # org_type (could be enhanced based on name)
            get_country_code(univ['country']),  # country_code
            univ.get('city') if univ.get('city') else None,  # city
            univ.get('state') if univ.get('state') else None,  # state_province
            univ['country'],  # location_text
        ))
    
    insert_org_sql = """
        INSERT INTO organizations 
        (canonical_name, display_name, normalized_name, org_type, country_code, 
         city, state_province, location_text, is_active, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, true, CURRENT_TIMESTAMP)
        ON CONFLICT (normalized_name, country_code, city) DO UPDATE
        SET display_name = EXCLUDED.display_name
        RETURNING id
    """
    
    org_ids = []
    try:
        for org in org_batch:
            cur.execute(insert_org_sql, org)
            org_id = cur.fetchone()[0]
            org_ids.append(org_id)
        conn.commit()
        print(f"   ✅ Inserted {len(org_ids):,} organizations")
    except Exception as e:
        conn.rollback()
        print(f"   ❌ Error inserting organizations: {e}")
        sys.exit(1)
    
    # Import org-test relationships
    print("\n🔗 Creating org-test acceptance relationships...")
    acceptance_batch = []
    
    for idx, univ in enumerate(universities):
        org_id = org_ids[idx]
        
        # Check each test
        if univ['TOEFL'] == 'TRUE':
            acceptance_batch.append((org_id, test_ids['TOEFL'], 'toefl'))
        if univ['IELTS'] == 'TRUE':
            acceptance_batch.append((org_id, test_ids['IELTS'], 'ielts'))
        if univ['PTE'] == 'TRUE':
            acceptance_batch.append((org_id, test_ids['PTE'], 'PTE'))
        if univ['Duolingo'] == 'TRUE':
            acceptance_batch.append((org_id, test_ids['Duolingo'], 'duolingo'))
    
    insert_acceptance_sql = """
        INSERT INTO org_test_acceptance 
        (organization_id, test_id, source_dataset, first_seen_at, created_at)
        VALUES (%s, %s, %s, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
        ON CONFLICT (organization_id, test_id) DO NOTHING
    """
    
    try:
        execute_batch(cur, insert_acceptance_sql, acceptance_batch, page_size=1000)
        conn.commit()
        print(f"   ✅ Created {len(acceptance_batch):,} test acceptance relationships")
    except Exception as e:
        conn.rollback()
        print(f"   ❌ Error creating relationships: {e}")
        sys.exit(1)
    
    # Generate statistics
    print("\n📊 IMPORT STATISTICS:")
    
    cur.execute("SELECT COUNT(*) FROM organizations")
    org_count = cur.fetchone()[0]
    print(f"   Total organizations: {org_count:,}")
    
    cur.execute("SELECT COUNT(*) FROM org_test_acceptance")
    acc_count = cur.fetchone()[0]
    print(f"   Total test acceptances: {acc_count:,}")
    
    cur.execute("""
        SELECT t.name, COUNT(*) 
        FROM org_test_acceptance ota 
        JOIN tests t ON ota.test_id = t.id 
        GROUP BY t.name
        ORDER BY COUNT(*) DESC
    """)
    print(f"\n   Acceptances by test:")
    for test_name, count in cur.fetchall():
        print(f"      {test_name}: {count:,}")
    
    cur.execute("""
        SELECT country_code, COUNT(*) 
        FROM organizations 
        GROUP BY country_code 
        ORDER BY COUNT(*) DESC 
        LIMIT 10
    """)
    print(f"\n   Top 10 countries:")
    for country, count in cur.fetchall():
        print(f"      {country}: {count:,}")
    
    # Close connection
    cur.close()
    conn.close()
    
    print("\n" + "=" * 70)
    print("✅ IMPORT COMPLETE!")
    print("=" * 70)
    print(f"\nImported: {org_count:,} organizations, {acc_count:,} test acceptances")
    print(f"Timestamp: {datetime.now()}")

if __name__ == '__main__':
    csv_path = '/Users/mmkh/Documents/Galvanize_Projects/test-selector/unique_universities.csv'
    import_data(csv_path)
