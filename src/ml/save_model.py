import os
import joblib

# =========================
# CREATE MODEL DIRECTORY
# =========================

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../model")
)

os.makedirs(BASE_DIR, exist_ok=True)


# =========================
# SAVE MODEL + ENCODERS
# =========================

def save_artifacts(model, district_le, city_le):

    # save trained model
    joblib.dump(
        model,
        os.path.join(BASE_DIR, "land_price_model.pkl")
    )

    # save encoders
    joblib.dump(
        district_le,
        os.path.join(BASE_DIR, "district_encoder.pkl")
    )

    joblib.dump(
        city_le,
        os.path.join(BASE_DIR, "city_encoder.pkl")
    )

    print("Models saved successfully in:", BASE_DIR)

