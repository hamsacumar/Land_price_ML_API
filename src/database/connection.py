from sqlalchemy import create_engine

DB_URL = "postgresql://landuser:password123@localhost:5432/landdb"

engine = create_engine(DB_URL)

def get_engine():
    return engine