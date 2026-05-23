from sqlalchemy import text
from src.database.connection import get_engine

engine = get_engine()


def filter_new_data(listings):

    print("Checking existing records...")

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT title FROM raw_land_data")
        ).fetchall()

    existing_titles = {row[0] for row in result}

    new_data = []

    for item in listings:

        # safety check
        if "title" in item and item["title"] not in existing_titles:
            new_data.append(item)

    print(f"New records found: {len(new_data)}")

    return new_data