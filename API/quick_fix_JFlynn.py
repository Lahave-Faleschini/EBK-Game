from database import SessionLocal
from models import Team

db = SessionLocal()

team = db.query(Team).filter(Team.name == "Minnesota Timberwolves").first()

print(team.id, team.name)