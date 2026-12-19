"""Build Canada's quarterly population estimates since 1946, for Canada and each province and territory, from
Statistics Canada table 17-10-0009-01 (Population estimates, quarterly):
https://www150.statcan.gc.ca/n1/tbl/csv/17100009-eng.zip
Writes data/population.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www150.statcan.gc.ca/n1/tbl/csv/17100009-eng.zip"


def main():
    data = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read()
    text = zipfile.ZipFile(io.BytesIO(data)).read("17100009.csv").decode("utf-8-sig")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        assert r["UOM"] == "Persons" and r["SCALAR_FACTOR"] == "units", r
        if r["VALUE"] == "":
            continue
        rows.append([r["REF_DATE"], r["GEO"], str(int(float(r["VALUE"]))), r["STATUS"]])
    regions = list(dict.fromkeys(r[1] for r in rows))
    assert regions[0] == "Canada" and len(rows) > 4000 and rows[0][0] == "1946-01-01", (regions[:2], len(rows))
    rows.sort(key=lambda r: (r[0], regions.index(r[1])))
    with open(ROOT / "data" / "population.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "region", "population", "status"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
