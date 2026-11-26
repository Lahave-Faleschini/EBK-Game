import requests
import pandas as pd
import time
from tqdm import tqdm

HEADERS = {"User-Agent": "Mozilla/5.0"}

POWER5_SCHOOLS = {
    # ACC
    "Boston College": 103, "Clemson": 228, "Duke": 150, "Florida State": 52,
    "Georgia Tech": 59, "Louisville": 97, "Miami": 2390, "North Carolina": 153,
    "NC State": 152, "Pittsburgh": 221, "Syracuse": 183, "Virginia": 258,
    "Virginia Tech": 259, "Wake Forest": 154,
    # Big Ten
    "Illinois": 356, "Iowa": 2294, "Indiana": 84, "Maryland": 120,
    "Michigan": 130, "Michigan State": 127, "Minnesota": 135, "Nebraska": 158,
    "Northwestern": 77, "Ohio State": 194, "Penn State": 213, "Purdue": 2509,
    "Rutgers": 164, "Wisconsin": 275,
    # Big 12
    "Baylor": 239, "BYU": 252, "Cincinnati": 2132, "Houston": 248,
    "Iowa State": 66, "Kansas": 2305, "Kansas State": 2306, "Oklahoma": 201,
    "Oklahoma State": 197, "TCU": 2628, "Texas": 251, "Texas Tech": 2641,
    "UCF": 2116, "West Virginia": 277,
    # Pac-12
    "Arizona": 12, "Arizona State": 9, "Cal": 25, "Colorado": 38,
    "Oregon": 2483, "Oregon State": 204, "Stanford": 24, "UCLA": 26,
    "USC": 30, "Utah": 254, "Washington": 264, "Washington State": 265,
    # SEC
    "Alabama": 333, "Arkansas": 8, "Auburn": 2, "Florida": 57,
    "Georgia": 61, "Kentucky": 96, "LSU": 99, "Mississippi State": 344,
    "Missouri": 142, "Ole Miss": 145, "South Carolina": 2579, "Tennessee": 2633,
    "Texas A&M": 245, "Vanderbilt": 238,
}

START_SEASON = 2005
END_SEASON = 2026

all_rows = []
skipped_mismatch_count = 0


def get_team_roster_ids(team_id, season):
    url = f"https://sports.core.api.espn.com/v2/sports/football/leagues/college-football/seasons/{season}/teams/{team_id}/athletes"
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return []
        data = r.json()
        return [item["$ref"] for item in data.get("items", [])]
    except Exception:
        return []


def get_athlete_detail(athlete_ref_url):
    try:
        r = requests.get(athlete_ref_url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


for school_name, team_id in POWER5_SCHOOLS.items():
    print(f"\nProcessing {school_name}...")

    for season in tqdm(range(START_SEASON, END_SEASON + 1)):
        athlete_refs = get_team_roster_ids(team_id, season)

        for ref_url in athlete_refs:
            detail = get_athlete_detail(ref_url)
            if not detail:
                continue

            # VALIDATION: cross-check the athlete's OWN team field against the
            # team_id we requested. ESPN's roster-list endpoint can return
            # athletes who don't actually belong there (confirmed via the
            # college basketball scrape) — skip anything that doesn't match.
            team_ref = detail.get("team", {}).get("$ref", "")
            athlete_team_id = None
            if team_ref:
                try:
                    athlete_team_id = int(team_ref.split("/teams/")[1].split("?")[0])
                except (IndexError, ValueError):
                    pass

            if athlete_team_id is not None and athlete_team_id != team_id:
                skipped_mismatch_count += 1
                continue  # this athlete's own record disagrees — don't trust this row

            all_rows.append({
                "School": school_name,
                "Season": season,
                "Player": detail.get("fullName", ""),
                "Jersey Number": detail.get("jersey", ""),
                "Position": detail.get("position", {}).get("abbreviation", ""),
                "Height": detail.get("displayHeight", ""),
                "Weight": detail.get("weight", ""),
            })

            time.sleep(0.2)

    # Save progress after each school in case of interruption
    pd.DataFrame(all_rows).to_excel("College_Football_Rosters_PARTIAL.xlsx", index=False)

df = pd.DataFrame(all_rows)
df.to_excel("College_Football_Rosters.xlsx", index=False)
print(f"\nDone! {len(df):,} rows saved to College_Football_Rosters.xlsx")
print(f"Skipped {skipped_mismatch_count:,} rows where the athlete's own team field disagreed with the requested team")