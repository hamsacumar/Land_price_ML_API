import pandas as pd
from src.database.connection import get_engine

engine = get_engine()

def transform():
    df = pd.read_sql("SELECT * FROM raw_land_data", engine)

    # CLEANING
    df = df.dropna(subset=["price", "size", "district"])

    df["price"] = df["price"].astype(float)
    df["size"] = df["size"].astype(int)

    df["road_access"] = df["road_access"].map({
        "yes": 1,
        "no": 0
    }).fillna(-1)

    df["price_per_perch"] = df["price"] / df["size"]

    # LOAD TO CLEAN TABLE
    df.to_sql(
        "clean_land_data",
        engine,
        if_exists="replace",
        index=False
    )

    print("ETL complete → clean_land_data updated")