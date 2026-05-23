import pandas as pd

#feature engineering for accuracy

def add_features(df):

    # 1. Price per perch
    df["price_per_perch"] = df["price"] / df["size"]

    # 2. Development score (example columns must exist)
    if all(col in df.columns for col in ["schools", "hospitals", "markets"]):
        df["development_score"] = (
            df["schools"] +
            df["hospitals"] +
            df["markets"]
        )

    return df