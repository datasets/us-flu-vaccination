# Fact check: us-flu-vaccination

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/vh55-3he6.csv.gz` (vaccine "Seasonal Influenza", geography "United States", month 5): dimension ">=6 Months" 2009-10 41.2, 2020-21 52.1 (maximum), 2023-24 47.2 (labelled "Greater than 6 Months flu"), 2024-25 43.8, 2025-26 43.8; "6 Months - 17 Years" 2010-11 51.0, 2019-20 63.7, 2025-26 51.4; ">=65 Years" 2020-21 75.2, 2025-26 64.4. States 2025-26, ">=6 Months", month 5: Idaho 32.2, Wyoming 34.3, Florida 34.8, District of Columbia 55.9, Vermont 57.2, Massachusetts 59.9 (50 areas reported).

Claims not in the data: the licence (17 U.S.C. 105); survey sources (NIS-Flu, BRFSS) and their tendency to overstate (CDC FluVaxView methods).
