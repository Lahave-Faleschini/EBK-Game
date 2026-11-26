import pandas as pd
from database import engine, SessionLocal
from models import Base, Team, TeamAlias, Player, roster, Jersey_Number

Base.metadata.create_all(engine)
db = SessionLocal()

ALIASES = {
    "Brooklyn Nets": ["Nets", "New Jersey Nets", "NJ Nets", "BKN", "BRK"],
    "Oklahoma City Thunder": ["Thunder", "OKC", "Seattle SuperSonics", "SuperSonics", "Seattle"],
    "New Orleans Pelicans": ["Pelicans", "New Orleans Hornets", "NO Hornets", "NOP"],
    "Memphis Grizzlies": ["Grizzlies", "Vancouver Grizzlies", "Vancouver", "MEM"],
    "Washington Wizards": ["Wizards", "Washington Bullets", "Bullets", "WAS"],
    "Charlotte Hornets": ["Hornets", "Charlotte Bobcats", "Bobcats", "CHA"],
    "Utah Jazz": ["Jazz", "New Orleans Jazz", "UTA"],
    "Sacramento Kings": ["Kings", "Kansas City Kings", "Cincinnati Royals", "Rochester Royals", "SAC"],
    "Atlanta Hawks": ["Hawks", "St. Louis Hawks", "Milwaukee Hawks", "Tri-Cities Blackhawks", "ATL"],
    "Golden State Warriors": ["Warriors", "San Francisco Warriors", "Philadelphia Warriors", "GSW"],
    "Los Angeles Lakers": ["Lakers", "Minneapolis Lakers", "LAL"],
    "Los Angeles Clippers": ["Clippers", "San Diego Clippers", "Buffalo Braves", "LAC"],
    "Houston Rockets": ["Rockets", "San Diego Rockets", "HOU"],
    "Phoenix Suns": ["Suns", "PHO", "PHX"],
    "Dallas Mavericks": ["Mavericks", "Mavs", "DAL"],
    "Miami Heat": ["Heat", "MIA"],
    "Chicago Bulls": ["Bulls", "CHI"],
    "Boston Celtics": ["Celtics", "BOS"],
    "San Antonio Spurs": ["Spurs", "SAS"],
    "Denver Nuggets": ["Nuggets", "DEN"],
    "Minnesota Timberwolves": ["Timberwolves", "Wolves", "MIN"],
    "Portland Trail Blazers": ["Trail Blazers", "Blazers", "POR"],
    "Toronto Raptors": ["Raptors", "TOR"],
    "Philadelphia 76ers": ["76ers", "Sixers", "PHI", "Syracuse Nationals"],
    "Detroit Pistons": ["Pistons", "Fort Wayne Pistons", "DET"],
    "Indiana Pacers": ["Pacers", "IND"],
    "Milwaukee Bucks": ["Bucks", "MIL"],
    "Cleveland Cavaliers": ["Cavaliers", "Cavs", "CLE"],
    "New York Knicks": ["Knicks", "NYK"],
    "Orlando Magic": ["Magic", "ORL"],
    "New Orleans Pelicans": ["Pelicans", "NOP"],
}

# Add aliases to database
for team_name, alias_list in ALIASES.items():
    team = db.query(Team).filter(Team.name == team_name).first()
    if team:
        for alias in alias_list:
            existing = db.query(TeamAlias).filter(
                TeamAlias.team_id == team.id,
                TeamAlias.alias == alias
            ).first()
            if not existing:
                db.add(TeamAlias(team_id=team.id, alias=alias))

db.commit()
print("✓ Aliases seeded")