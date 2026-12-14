from __future__ import annotations

from engine.tools.sanctions_screening import _parse_uk_csv

HEADER = (
    "Name 6,Name 1,Name 2,Name 3,Name 4,Name 5,Title,Name Non-Latin Script,Non-Latin Script Type,"
    "Non-Latin Script Language,DOB,Town of Birth,Country of Birth,Nationality,Passport Number,"
    "Passport Details,National Identification Number,National Identification Details,Position,"
    "Address 1,Address 2,Address 3,Address 4,Address 5,Address 6,Post/Zip Code,Country,"
    "Other Information,Group Type,Alias Type,Alias Quality,Regime,Listed On,"
    "UK Sanctions List Date Designated,Last Updated,Group ID"
)

CONLIST = "\r\n".join([
    "Last Updated,14/12/2026",
    HEADER,
    'KONY,Joseph,,,,,,,,,00/00/1959,,Uganda,,,,,,,,,,,,Basse-Kotto,,Central African Republic,'
    '"(UK Sanctions List Ref):CAF0010. (UN Ref):CFi.009.",Individual,Primary name,,'
    "Central African Republic,07/03/2016,07/03/2016,01/02/2021,13344",
    'KONY,Josef,,,,,,,,,00/00/1959,,Uganda,,,,,,,,,,,,Basse-Kotto,,Central African Republic,'
    '"(UK Sanctions List Ref):CAF0010. (UN Ref):CFi.009.",Individual,AKA,Good quality,'
    "Central African Republic,07/03/2016,07/03/2016,01/02/2021,13344",
    "HAJI KHAIRULLAH HAJI SATTAR MONEY EXCHANGE,,,,,,,,,,,,,,,,,,,Branch Office 12,,,,,,,Afghanistan,"
    '"(UK Sanctions List Ref):AFG0001.",Entity,Primary name,,Afghanistan,29/06/2012,29/06/2012,04/08/2026,12703',
    "",
]).encode("utf-8")


def test_parse_uk_csv_reads_rows_after_the_last_updated_line():
    entries = {e["id"]: e for e in _parse_uk_csv(CONLIST)}
    assert set(entries) == {"13344", "12703"}
    assert entries["13344"]["name"] == "KONY Joseph"
    assert entries["13344"]["aliases"] == ["KONY Josef"]


def test_parse_uk_csv_types_individuals_from_group_type():
    entries = {e["id"]: e for e in _parse_uk_csv(CONLIST)}
    assert entries["13344"]["type"] == "individual"
    assert entries["12703"]["type"] == "entity"
    assert entries["12703"]["programs"] == ["Afghanistan"]
