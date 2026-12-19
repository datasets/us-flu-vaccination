"""Build data/*.csv from CDC FluVaxView coverage (archive/vh55-3he6.csv.gz), seasonal influenza vaccine only.

- end-of-season.csv: cumulative coverage at the end of May (month 5), the season's end-of-season estimate, for
  the US, HHS regions and states, by age group and race and ethnicity.
- national-by-month.csv: the US cumulative coverage month by month through each season, by age group.
CDC labels the 2023-24 national all-ages rows differently ("Greater than 6 Months flu" and so on); they are mapped
to the usual labels. "NR" (not reported: sample too small) is left out.

    python3 scripts/build.py
"""
import csv, gzip, io, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LABELS = {"Greater than 6 Months flu": ">=6 Months", "Greater than 18 Years flu": ">=18 Years", "Greater 65": ">=65 Years"}
GROUP_NAMES = {">=6 Months": "6 months and over", ">=18 Years": "18 and over", ">=65 Years": "65 and over",
               "6 Months - 17 Years": "6 months to 17", "6 Months - 4 Years": "6 months to 4", "5-12 Years": "5 to 12",
               "13-17 Years": "13 to 17", "18-64 Years": "18 to 64", "18-49 Years": "18 to 49", "50-64 Years": "50 to 64",
               "18-49 Years at High Risk": "18 to 49 at high risk", "18-49 Years not at High Risk": "18 to 49 not at high risk",
               "18-64 Years at High Risk": "18 to 64 at high risk", "18-64 Years not at High Risk": "18 to 64 not at high risk"}
SEASON_MONTHS = [7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5]


def ci(s):
    m = re.match(r"\s*([\d.]+)\s*to\s*([\d.]+)", s or "")
    return (m[1], m[2]) if m else ("", "")


def main():
    text = gzip.decompress((ROOT / "archive" / "vh55-3he6.csv.gz").read_bytes()).decode("utf-8")
    rows = [r for r in csv.DictReader(io.StringIO(text)) if r["vaccine"] == "Seasonal Influenza"]
    eos, nat, seen = [], [], set()
    for r in rows:
        if r["geography_type"] == "Counties" or r["dimension_type"] not in ("Age", "Race and Ethnicity"):
            continue
        est = r["coverage_estimate"].strip()
        if not re.fullmatch(r"[\d.]+", est):
            continue
        dim = LABELS.get(r["dimension"], r["dimension"])
        group = GROUP_NAMES.get(dim, dim) if r["dimension_type"] == "Age" else dim
        lo, hi = ci(r["_95_ci"])
        base = {"season": r["year_season"], "season_start": int(r["year_season"][:4]), "geography": r["geography"],
                "geography_type": "National" if r["geography"] == "United States" else ("HHS region" if r["geography"].startswith("Region") else "State or local area"),
                "group_type": "Age" if r["dimension_type"] == "Age" else "Race and ethnicity", "group": group,
                "coverage_pct": est, "ci_low": lo, "ci_high": hi, "sample_size": r["population_sample_size"].strip()}
        month = int(r["month"])
        if month == 5:
            key = (base["season"], base["geography"], base["group_type"], base["group"])
            assert key not in seen, key
            seen.add(key)
            eos.append(base)
        if r["geography"] == "United States" and r["dimension_type"] == "Age":
            y0 = int(r["year_season"][:4])
            nat.append({"season": r["year_season"], "month": f"{y0 if month >= 7 else y0 + 1}-{month:02d}",
                        "months_into_season": SEASON_MONTHS.index(month) + 1, "group": group, "coverage_pct": est,
                        "ci_low": lo, "ci_high": hi})
    order = {"National": 0, "HHS region": 1, "State or local area": 2}
    eos.sort(key=lambda r: (order[r["geography_type"]], r["geography"], r["group_type"], r["group"], r["season"]))
    nat.sort(key=lambda r: (r["group"], r["season"], r["months_into_season"]))
    (ROOT / "data").mkdir(exist_ok=True)
    for name, out in (("end-of-season.csv", eos), ("national-by-month.csv", nat)):
        with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(out)
        print(name, len(out))


if __name__ == "__main__":
    main()
