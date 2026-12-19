"""Download CDC's influenza vaccination coverage for all ages (FluVaxView, data.cdc.gov vh55-3he6) into archive/,
gzipped (about 33 MB uncompressed). Rewrites nothing when unchanged.

    python3 scripts/fetch.py
"""
import gzip, hashlib, json, pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = "https://data.cdc.gov/resource/vh55-3he6.csv?$limit=2000000&$order=:id"
HEADER = b'"vaccine","geography_type","geography","fips","year_season","month","dimension_type","dimension","coverage_estimate","_95_ci","population_sample_size"'


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "datahub.io data bot"})
    with urllib.request.urlopen(req, timeout=600) as r:
        body = r.read()
    if not body.startswith(HEADER) or body.count(b"\n") < 200_000:
        raise SystemExit("unexpected response")
    sha = hashlib.sha256(body).hexdigest()
    src = ROOT / "archive" / "source.json"
    if src.exists() and json.loads(src.read_text())["sha256"] == sha:
        print("unchanged")
        return
    (ROOT / "archive" / "vh55-3he6.csv.gz").write_bytes(gzip.compress(body, mtime=0))
    src.write_text(json.dumps({"url": URL, "sha256": sha, "note": "sha256 of the uncompressed CSV"}, indent=2) + "\n")
    print("fetched", body.count(b"\n"), "lines")


if __name__ == "__main__":
    main()
