"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
CI = [F("ci_low", "number", "Lower bound of the 95% confidence interval."), F("ci_high", "number", "Upper bound of the 95% confidence interval.")]
pkg = {
    "name": "us-flu-vaccination",
    "title": "US Flu Vaccination Coverage by Season, State and Age since 2009",
    "description": "Fewer Americans get a flu shot than before COVID: 44% of people aged 6 months and over were vaccinated in the 2024-25 and 2025-26 seasons, against 52% in 2019-20; among children it fell from 64% in 2019-20 to 51% in 2025-26. End-of-season flu vaccination coverage for the US, HHS regions and states, by age group and race and ethnicity, every season since 2009-10, plus national coverage month by month, from CDC's FluVaxView.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "flu vaccination rate US", "flu shot coverage by state", "influenza vaccine uptake by age", "FluVaxView data",
        "flu vaccination children decline", "flu vaccine 65 and over coverage", "flu shot by race and ethnicity", "CDC flu vaccination coverage",
        "flu season 2025-26 vaccination", "vaccine hesitancy flu", "flu vaccination since 2009", "influenza vaccination by season",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: a work of the Centers for Disease Control and Prevention (17 U.S.C. 105)",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [
        {"title": "CDC, Influenza Vaccination Coverage for All Ages (6+ Months), data.cdc.gov dataset vh55-3he6 (FluVaxView)", "path": "https://data.cdc.gov/Flu-Vaccinations/Influenza-Vaccination-Coverage-for-All-Ages-6-Mont/vh55-3he6"},
        {"title": "CDC FluVaxView", "path": "https://www.cdc.gov/fluvaxview/"},
    ],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"end-of-season": {"minRows": 18000, "key": ["season", "geography", "group_type", "group"], "maxKeyLoss": 0.01}}}},
    "resources": [
        {"path": "data/end-of-season.csv", "name": "end-of-season", "title": "Flu vaccination coverage at the end of each season (end of May), US, regions and states",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("season", "string", "Flu season, July to June (for example 2025-26)."), F("season_start", "integer", "First year of the season."),
             F("geography", "string", "United States, HHS region (Region 1 to 10), state, DC or local area (some cities and territories)."),
             F("geography_type", "string", "National, HHS region, or State or local area.", constraints={"enum": ["National", "HHS region", "State or local area"]}),
             F("group_type", "string", "Age or Race and ethnicity.", constraints={"enum": ["Age", "Race and ethnicity"]}),
             F("group", "string", "Age group (for example 6 months and over, 6 months to 17, 65 and over) or race and ethnicity group (for all ages 6 months and over)."),
             F("coverage_pct", "number", "Percent vaccinated by the end of May (cumulative since July), as CDC estimates."),
         ] + CI + [F("sample_size", "integer", "Survey sample size behind the estimate.")], "primaryKey": ["season", "geography", "group_type", "group"]}},
        {"path": "data/national-by-month.csv", "name": "national-by-month", "title": "US flu vaccination coverage month by month through each season, by age group",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("season", "string", "Flu season."), F("month", "yearmonth", "Month (YYYY-MM)."),
             F("months_into_season", "integer", "1 for July, 11 for May."), F("group", "string", "Age group."),
             F("coverage_pct", "number", "Percent vaccinated by the end of the month (cumulative since July)."),
         ] + CI, "primaryKey": ["season", "month", "group"]}},
    ],
    "views": [{
        "name": "coverage-by-season",
        "title": "Fewer Americans get a flu shot than before COVID: 44% in 2025-26, against 52% in 2019-20",
        "description": "Percent of people vaccinated against flu by the end of each season: everyone 6 months and over (black), adults 65 and over (grey, top) and children 6 months to 17 (orange), 2009-10 to 2025-26.",
        "resourceName": "end-of-season",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Season beginning"},
            "y": {"grid": True, "label": "Vaccinated by end of season (%)", "domain": [30, 80]},
            "marks": [
                {"type": "line", "x": "season_start", "y": "coverage_pct", "stroke": "#111827", "filter": [{"field": "geography", "eq": "United States"}, {"field": "group", "eq": "6 months and over"}]},
                {"type": "line", "x": "season_start", "y": "coverage_pct", "stroke": "#9ca3af", "filter": [{"field": "geography", "eq": "United States"}, {"field": "group", "eq": "65 and over"}]},
                {"type": "line", "x": "season_start", "y": "coverage_pct", "stroke": "#c2410c", "filter": [{"field": "geography", "eq": "United States"}, {"field": "group", "eq": "6 months to 17"}]},
                {"type": "text", "staticData": [{"x": 2010, "y": 66.6, "label": "65 and over"}], "x": "x", "y": "y", "text": "label", "dy": -10, "textAnchor": "start"},
                {"type": "text", "staticData": [{"x": 2014, "y": 59.3, "label": "Children"}], "x": "x", "y": "y", "text": "label", "dy": -10},
                {"type": "text", "staticData": [{"x": 2011, "y": 41.8, "label": "Everyone 6 months and over"}], "x": "x", "y": "y", "text": "label", "dy": 16, "textAnchor": "start"},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
