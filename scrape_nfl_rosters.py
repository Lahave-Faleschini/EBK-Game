import pandas as pd

all_rows = []

# nflverse hosts one CSV per season as a direct download — no scraping needed
START_SEASON = 1960   # nflverse roster data is most reliable from here forward
END_SEASON = 2026

for season in range(START_SEASON, END_SEASON + 1):
    url = f"https://github.com/nflverse/nflverse-data/releases/download/rosters/roster_{season}.csv"
    print(f"Downloading {season}...")

    try:
        df_season = pd.read_csv(url)
        df_season["season_used"] = season
        all_rows.append(df_season)
    except Exception as e:
        print(f"  Skipped {season}: {e}")

# Combine every season into one big dataframe
full_df = pd.concat(all_rows, ignore_index=True)

print(f"\nTotal rows collected: {len(full_df):,}")
print("Columns:", list(full_df.columns))

output_file = "NFL_Rosters_1999_Present.xlsx"
full_df.to_excel(output_file, index=False)

print(f"Saved to {output_file}")