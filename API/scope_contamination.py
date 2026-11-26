from database import SessionLocal
from models import Player, Team, roster
from collections import defaultdict

db = SessionLocal()

print("Scanning for players with 2+ distinct NCAAB teams in the SAME season...")
print("(a player can transfer between seasons, but not exist on two rosters in one season)\n")

# Pull all NCAAB roster rows joined with team names
rows = (
    db.query(roster.player_id, roster.year, Team.name, Team.id)
    .join(Team, roster.team_id == Team.id)
    .filter(Team.league == "NCAAB")
    .all()
)

# Group by (player_id, year) -> set of team names
by_player_year = defaultdict(set)
for player_id, year, team_name, team_id in rows:
    by_player_year[(player_id, year)].add(team_name)

# Find contaminated (player, year) pairs
contaminated = {k: v for k, v in by_player_year.items() if len(v) > 1}

print(f"Total (player, season) pairs checked: {len(by_player_year):,}")
print(f"Contaminated (player, season) pairs found: {len(contaminated):,}")

# Break down by year
by_year = defaultdict(int)
school_pair_counts = defaultdict(int)
for (player_id, year), teams in contaminated.items():
    by_year[year] += 1
    pair = tuple(sorted(teams))
    school_pair_counts[pair] += 1

print("\nContamination count by season:")
for year in sorted(by_year):
    print(f"  {year}: {by_year[year]} affected player-seasons")

print("\nTop 15 most common contaminated school pairings:")
for pair, count in sorted(school_pair_counts.items(), key=lambda x: -x[1])[:15]:
    print(f"  {count:>4}x — {' <-> '.join(pair)}")

# Total distinct players affected at all
affected_players = {pid for (pid, year) in contaminated.keys()}
print(f"\nTotal distinct players affected (at least one contaminated season): {len(affected_players):,}")

db.close()