import pandas as pd
from src.database.connection import get_engine

engine = get_engine()

def export_csv():

    query = """
        SELECT
            size AS size,
            district,
            city,
            road_access,
            price
        FROM clean_land_data
    """

    df = pd.read_sql(query, engine)

    df.to_csv("land_prices.csv", index=False)

    print("CSV created → land_prices.csv")