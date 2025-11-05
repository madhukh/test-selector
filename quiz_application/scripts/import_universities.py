#!/usr/bin/env python3
"""
Import unique_universities.csv into PostgreSQL tables:
  - organizations
  - org_test_acceptance (based on TOEFL/IELTS/PTE/Duolingo flags)

Usage:
  DATABASE_URL=postgresql://user:pass@localhost:5432/testselector_db \
  python3 quiz_application/scripts/import_universities.py \
    --csv \
    "/Users/mmkh/Documents/Galvanize_Projects/test-selector/unique_universities.csv"

Notes:
  - Idempotent: uses ON CONFLICT DO NOTHING on unique keys
  - Minimal country mapping; leaves country_code NULL if not found
  - Expects tests seeded by schema_postgresql.sql (TOEFL, IELTS, PTE, Duolingo)
"""

import os
import csv
import argparse
import sys
import re
from typing import Dict, Optional

import psycopg2
from psycopg2.extras import execute_batch, Json


def get_db_conn() -> psycopg2.extensions.connection:
    dsn = os.getenv(
        "DATABASE_URL",
        "postgresql://testselector_app:change_me@localhost:5432/testselector_db",
    )
    return psycopg2.connect(dsn)


def normalize_name(name: str) -> str:
    if not name:
        return ""
    # Lowercase, remove quotes and extra punctuation, collapse whitespace
    s = name.lower().strip()
    s = s.replace('"', '').replace("'", "")
    s = re.sub(r"[\,\.;:!\?\(\)\[\]\{\}&]", " ", s)
    s = s.replace("-", " ").replace("/", " ")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def load_test_ids(cur) -> Dict[str, int]:
    cur.execute("SELECT id, name FROM tests WHERE is_active = TRUE;")
    rows = cur.fetchall()
    name_to_id = {r[1].strip().lower(): r[0] for r in rows}
    # Friendly aliases
    aliases = {
        "toefl ibt": "toefl",
        "ielts academic": "ielts",
        "duolingo english test": "duolingo",
        "pte academic": "pte",
    }
    for alias, canon in aliases.items():
        if canon in name_to_id and alias not in name_to_id:
            name_to_id[alias] = name_to_id[canon]
    return name_to_id


def get_existing_countries(cur) -> Dict[str, str]:
    cur.execute("SELECT code, name FROM countries;")
    return {row[0]: row[1] for row in cur.fetchall()}


def map_country_name_to_code(country_name: str) -> Optional[str]:
    if not country_name:
        return None
    name = country_name.strip().lower()
    mapping = {
        # Seeded in schema by default
        "united states": "USA",
        "usa": "USA",
        "united kingdom": "GBR",
        "uk": "GBR",
        "canada": "CAN",
        "australia": "AUS",
        "new zealand": "NZL",
        "germany": "DEU",
        "france": "FRA",
        "netherlands": "NLD",
        "singapore": "SGP",
        "ireland": "IRL",
        # Common extras (inserted on-the-fly if missing)
        "india": "IND",
        "china": "CHN",
        "japan": "JPN",
        "south korea": "KOR",
        "hong kong": "HKG",
        "united arab emirates": "ARE",
        "uae": "ARE",
        "saudi arabia": "SAU",
        "south africa": "ZAF",
        "brazil": "BRA",
        "mexico": "MEX",
        "argentina": "ARG",
        "chile": "CHL",
        "malaysia": "MYS",
        "thailand": "THA",
        "philippines": "PHL",
        "indonesia": "IDN",
        "vietnam": "VNM",
        "pakistan": "PAK",
        "bangladesh": "BGD",
        "sri lanka": "LKA",
        "nepal": "NPL",
        "egypt": "EGY",
        "nigeria": "NGA",
        "kenya": "KEN",
        "ghana": "GHA",
        "turkey": "TUR",
        "israel": "ISR",
        "poland": "POL",
        "russia": "RUS",
        "czech republic": "CZE",
        "austria": "AUT",
        "switzerland": "CHE",
        "belgium": "BEL",
        "portugal": "PRT",
        "greece": "GRC",
        "spain": "ESP",
        "italy": "ITA",
        "sweden": "SWE",
        "norway": "NOR",
        "denmark": "DNK",
        "finland": "FIN",
    }
    return mapping.get(name)


def ensure_country(cur, code: str, name: str):
    cur.execute("SELECT 1 FROM countries WHERE code = %s;", (code,))
    if cur.fetchone():
        return
    cur.execute(
        """
        INSERT INTO countries (code, name, region, requires_english_test, accepts_home_testing, processing_speed)
        VALUES (%s, %s, NULL, TRUE, TRUE, 'medium')
        ON CONFLICT (code) DO NOTHING
        """,
        (code, name),
    )


def main(csv_path: str) -> None:
    conn = get_db_conn()
    conn.autocommit = False
    try:
        with conn.cursor() as cur:
            test_ids = load_test_ids(cur)
            existing_countries = get_existing_countries(cur)

            # Prepare insert statements
            insert_org_sql = (
                """
                INSERT INTO organizations (
                    canonical_name, display_name, normalized_name,
                    org_type, country_code, city, state_province, location_text,
                    source_datasets, is_active
                ) VALUES (
                    %(canonical_name)s, %(display_name)s, %(normalized_name)s,
                    %(org_type)s, %(country_code)s, %(city)s, %(state_province)s, %(location_text)s,
                    %(source_datasets)s, TRUE
                )
                ON CONFLICT (normalized_name, country_code, city) DO NOTHING
                RETURNING id
                """
            )

            # We'll resolve test IDs by name once
            name_to_flag = [
                ("TOEFL", "toefl"),
                ("IELTS", "ielts"),
                ("PTE", "pte"),
                ("Duolingo", "duolingo"),
            ]

            # Cache organization unique key to id
            org_key_to_id: Dict[str, int] = {}

            # Batch insert org_test_acceptance
            ota_params = []

            def upsert_org_get_id(row: Dict[str, str]) -> Optional[int]:
                display = (row.get("org_name") or "").strip()
                canonical = display
                normalized = normalize_name(display)
                city = (row.get("city") or "").strip() or None
                state = (row.get("state") or "").strip() or None
                country_name = (row.get("country") or "").strip()
                # Map to ISO-3; insert into countries if missing
                country_code = map_country_name_to_code(country_name)
                if country_code:
                    if country_code not in existing_countries:
                        ensure_country(cur, country_code, country_name or country_code)
                        existing_countries[country_code] = country_name or country_code
                location_text = ", ".join([p for p in [city, state, country_name] if p]) or None
                org_type = "university"

                key = f"{normalized}|{country_code}|{city or ''}"
                if key in org_key_to_id:
                    return org_key_to_id[key]

                sources = [
                    canon for name, canon in name_to_flag
                    if (row.get(name) or "").upper() == "TRUE"
                ]

                cur.execute(
                    insert_org_sql,
                    {
                        "canonical_name": canonical,
                        "display_name": display,
                        "normalized_name": normalized,
                        "org_type": org_type,
                        "country_code": country_code,
                        "city": city,
                        "state_province": state,
                        "location_text": location_text,
                        "source_datasets": Json(sources),
                    },
                )
                res = cur.fetchone()
                if res and res[0]:
                    org_id = res[0]
                    org_key_to_id[key] = org_id
                    return org_id

                # If conflict (already exists), retrieve the id
                cur.execute(
                    """
                    SELECT id FROM organizations
                    WHERE normalized_name = %s AND country_code IS NOT DISTINCT FROM %s AND city IS NOT DISTINCT FROM %s
                    """,
                    (normalized, country_code, city),
                )
                r = cur.fetchone()
                if r:
                    org_id = r[0]
                    org_key_to_id[key] = org_id
                    return org_id
                return None

            inserted = 0
            with open(csv_path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    org_id = upsert_org_get_id(row)
                    if not org_id:
                        continue
                    inserted += 1

                    # Build org_test_acceptance rows per TRUE flag
                    for col_name, canon in name_to_flag:
                        val = (row.get(col_name) or "").strip().upper()
                        if val == "TRUE":
                            test_id = test_ids.get(canon)
                            if not test_id:
                                continue
                            ota_params.append(
                                {
                                    "organization_id": org_id,
                                    "test_id": test_id,
                                    "source_dataset": canon,
                                }
                            )

            if ota_params:
                execute_batch(
                    cur,
                    """
                    INSERT INTO org_test_acceptance (
                        organization_id, test_id, source_dataset
                    ) VALUES (
                        %(organization_id)s, %(test_id)s, %(source_dataset)s
                    )
                    ON CONFLICT (organization_id, test_id) DO NOTHING
                    """,
                    ota_params,
                    page_size=1000,
                )

            conn.commit()
            print(f"Import complete. Organizations processed: {inserted}, org_test_acceptance rows: {len(ota_params)}")

    except Exception as e:
        conn.rollback()
        print(f"ERROR: {e}")
        sys.exit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Import universities CSV into PostgreSQL")
    parser.add_argument(
        "--csv",
        dest="csv_path",
        required=True,
        help="Path to unique_universities.csv",
    )
    args = parser.parse_args()
    main(args.csv_path)


