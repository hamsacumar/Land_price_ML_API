import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from src.features.feature_engineering import add_features
import joblib
from pathlib import Path

def preprocess():

    # =========================
    # 1. LOAD DATASET
    # =========================
    BASE_DIR = Path(__file__).resolve().parents[2]
    csv_path = BASE_DIR / "land_prices.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)

    print("RAW DF SHAPE:", df.shape)
    print(df.head())

    # =========================
    # 2. FEATURE ENGINEERING
    # =========================
    #use domain knowledge (land pricing logic) to improve accuracy

    df = add_features(df)
    print("AFTER FEATURE ENGINEERING:", df.shape)

    # =========================
    # 3. CLEAN DATA SAFELY
    # =========================
    #df = df.dropna()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["size"] = pd.to_numeric(df["size"], errors="coerce")

    # Drop only critical missing values
    df = df.dropna(subset=["price", "size"])

    # Fill categorical missing values
    df["city"] = df["city"].fillna("Unknown")
    df["district"] = df["district"].fillna("Unknown")

    # Safe road_access mapping (NO LabelEncoder here)
    df["road_access"] = df["road_access"].astype(str).str.lower().map({
        "yes": 1,
        "no": 0,
        "1": 1,
        "0": 0,
        "true": 1,
        "false": 0,
        "nan": 0
    }).fillna(0)

    # =========================
    # 4. VALIDATION CHECK (IMPORTANT)
    # =========================
    print("FINAL DF SHAPE:", df.shape)

    if len(df) < 5:
        raise ValueError(f"Not enough data after cleaning: {len(df)} rows")

    print(df.head())

    # =========================
    # 5. ENCODING
    # =========================
    # 3. Encode categorical data (it create mapping where text to number
    # because macine don't understand text)
    # Gampaha → 0
    # Colombo → 1
    # Negombo → 2

    district_le = LabelEncoder()
    city_le = LabelEncoder()

    df["district"] = district_le.fit_transform(df["district"])
    df["city"] = city_le.fit_transform(df["city"])

    # =========================
    # 6. SAVE ENCODERS
    # =========================
    MODEL_DIR = BASE_DIR / "model"
    MODEL_DIR.mkdir(exist_ok=True)

    joblib.dump(district_le, MODEL_DIR / "district_encoder.pkl")
    joblib.dump(city_le, MODEL_DIR / "city_encoder.pkl")

    # =========================
    # 7. SPLIT FEATURES / TARGET
    # =========================
    # | Variable | Meaning                                            |
    # | -------- | -------------------------------------------------- |
    # | X        | input features (district, city, road_access, size) |
    # | y        | target (price)                                     |

    X = df.drop("price", axis=1)
    y = df["price"]

    print("X SHAPE:", X.shape)
    print("Y SHAPE:", y.shape)

    # =========================
    # 8. TRAIN TEST SPLIT (SAFE)
    # =========================
    # | Dataset   | Purpose        |
    # | --------- | -------------- |
    # | 80% train | teach model    |
    # | 20% test  | evaluate model |

    if len(df) < 10:
        test_size = 0.1
    else:
        test_size = 0.2

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=42
    )


    # =========================
    # 9. RETURN
    # =========================
    encoders = {
        "district": district_le,
        "city": city_le
    }

    return X_train, X_test, y_train, y_test, encoders

if __name__ == "__main__":
    preprocess()