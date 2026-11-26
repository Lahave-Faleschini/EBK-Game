from nba_api.stats.endpoints import commonteamroster, teaminfocommon
from nba_api.stats.static import teams
import pandas as pd
import time
from tqdm import tqdm

all_rows = []

# Get all NBA teams
nba_teams = teams.get_teams()

START_SEASON = 1947
END_SEASON = 1979

for season_year in range(START_SEASON, END_SEASON + 1):
    season_str = f"{season_year}-{str(season_year + 1)[-2:]}"
    print(f"\nProcessing {season_str}")

    for team in tqdm(nba_teams):
        try:
            roster = commonteamroster.CommonTeamRoster(
                team_id=team["id"],
                season=season_str
            )
            df_roster = roster.get_data_frames()[0]

            for _, player in df_roster.iterrows():
                all_rows.append({
                    "Season": season_str,
                    "Team": team["full_name"],
                    "Team_Abbrev": team["abbreviation"],
                    "Player": player["PLAYER"],
                    "Jersey Number": player.get("NUM", ""),
                    "Position": player.get("POSITION", ""),
                    "College": player.get("SCHOOL", "")
                })

            time.sleep(1.0)  # be respectful, avoid getting blocked

        except Exception as e:
            print(f"Error {team['abbreviation']} {season_str}: {e}")
            time.sleep(2.0)  # wait longer if something went wrong
            continue

# Save to Excel
df = pd.DataFrame(all_rows)
output_file = "NBA_Rosters_1947-1979.xlsx"
df.to_excel(output_file, index=False)

print(f"\nDone! {len(df):,} rows saved to {output_file}")