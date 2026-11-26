import pandas as pd

files = [
    "NBA_Rosters_1947-1979.xlsx",   # adjust filename below if it doesn't match exactly
    "NBA_Rosters_1980_Present.xlsx",
    "NBA_Rosters2026.xlsx",
]

for f in files:
    try:
        df = pd.read_excel(f)
        print(f"\n=== {f} ===")
        print(f"Rows: {len(df):,}")
        print(f"Columns: {df.columns.tolist()}")
        print("Sample row:")
        print(df.iloc[0].to_dict())
    except FileNotFoundError:
        print(f"\n=== {f} ===")
        print("FILE NOT FOUND — check exact filename in your API folder")
    except Exception as e:
        print(f"\n=== {f} ===")
        print(f"ERROR reading file: {e}")