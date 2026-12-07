"""Unit tests for the DPD rules: date parsing, company grouping and the
psychiatric drug flag. They use tiny inline data, so no network or raw
extract is needed.

Run from the project folder:
    pytest
"""

import importlib.util
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The build script's file name starts with a digit, so load it by path.
_spec = importlib.util.spec_from_file_location("build_database", ROOT / "scripts" / "01_build_database.py")
build_database = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_database)


def test_parse_date_reads_both_dpd_formats():
    assert build_database.parse_date("01-JAN-2024") == "2024-01-01"
    assert build_database.parse_date("2024-03-05") == "2024-03-05"


def test_parse_date_returns_none_for_blank_or_bad_values():
    assert build_database.parse_date("") is None
    assert build_database.parse_date(None) is None
    assert build_database.parse_date("not a date") is None


def test_company_variants_group_to_one_name():
    # README: "Pfizer Canada Inc." and "PFIZER CANADA ULC" count as one company.
    clean = build_database.clean_company
    assert clean("Pfizer Canada Inc.") == "PFIZER CANADA"
    assert clean("PFIZER CANADA ULC") == "PFIZER CANADA"


def test_company_legal_suffixes_and_ampersands_are_handled():
    clean = build_database.clean_company
    assert clean("Teva Canada Limited") == "TEVA CANADA"
    assert clean("Procter & Gamble") == "PROCTER AND GAMBLE"


# Each row: drug_code, class, ATC code, schedule, company name.
# The rows cover each exclusion rule in README "Definitions".
FIXTURE_DRUGS = [
    ("1", "Human", "N06AB06", "PRESCRIPTION", "Apotex Inc"),       # sertraline: psychiatric
    ("2", "Human", "N01AX03", "PRESCRIPTION", "Janssen Inc"),      # ketamine: anaesthetic, not psychiatric
    ("3", "Human", "N07BB04", "PRESCRIPTION", "Apotex Inc"),       # naltrexone: ATC N07, not psychiatric
    ("4", "Veterinary", "N05AH04", "PRESCRIPTION", "Apotex Inc"),  # not human, so excluded
    ("5", "Human", "N06AB03", "HOMEOPATHIC", "Boiron Canada"),     # homeopathic, so excluded
    ("6", "Human", "N05AN01", "PRESCRIPTION", "Apotex Inc"),       # lithium: counted under N05A
]

SCHEMA = """
CREATE TABLE drug (drug_code TEXT, din TEXT, brand_name TEXT, class TEXT, extract TEXT, number_of_ais TEXT);
CREATE TABLE company (drug_code TEXT, company_name TEXT);
CREATE TABLE company_clean (company_name TEXT PRIMARY KEY, company_group TEXT);
CREATE TABLE status (drug_code TEXT, current_status_flag TEXT, status TEXT, history_date TEXT);
CREATE TABLE therapeutic_class (drug_code TEXT, tc_atc_number TEXT, tc_atc TEXT);
CREATE TABLE schedule (drug_code TEXT, schedule TEXT);
"""


def build_fixture_db():
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    for code, drug_class, atc, schedule, company in FIXTURE_DRUGS:
        con.execute("INSERT INTO drug VALUES (?, ?, ?, ?, ?, ?)",
                    (code, f"DIN{code}", f"BRAND {code}", drug_class, "marketed", "1"))
        con.execute("INSERT INTO company VALUES (?, ?)", (code, company))
        con.execute("INSERT INTO therapeutic_class VALUES (?, ?, ?)", (code, atc, "name"))
        con.execute("INSERT INTO schedule VALUES (?, ?)", (code, schedule))
    names = {company for _, _, _, _, company in FIXTURE_DRUGS}
    con.executemany("INSERT INTO company_clean VALUES (?, ?)",
                    [(name, build_database.clean_company(name)) for name in sorted(names)])
    con.executescript((ROOT / "sql" / "00_views.sql").read_text(encoding="utf-8"))
    return con


def test_analysis_set_drops_veterinary_and_homeopathic_products():
    con = build_fixture_db()
    codes = [row[0] for row in con.execute("SELECT drug_code FROM v_analysis ORDER BY drug_code")]
    assert codes == ["1", "2", "3", "6"]


def test_psychiatric_flag_is_atc_n05_or_n06_only():
    con = build_fixture_db()
    flags = con.execute("SELECT drug_code, is_psych FROM v_analysis ORDER BY drug_code").fetchall()
    assert flags == [("1", 1), ("2", 0), ("3", 0), ("6", 1)]
