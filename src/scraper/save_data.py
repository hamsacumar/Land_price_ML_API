import pandas as pd
from src.database.connection import get_engine

engine = get_engine()

def save_to_db(data):
    if not data:
        print("No new data found")
        return

    df = pd.DataFrame(data)

    df.to_sql(
        "raw_land_data",
        engine,
        if_exists="append",
        index=False
    )

    print("Saved to PostgreSQL")