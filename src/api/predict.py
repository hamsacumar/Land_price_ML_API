from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import os

app = FastAPI()

# =========================================
# GLOBAL VARIABLES
# =========================================

model = None
district_encoder = None
city_encoder = None
road_encoder = None


# =========================================
# LOAD MODEL FUNCTION
# =========================================

def load_artifacts():

    global model
    global district_encoder
    global city_encoder
    global road_encoder

    # avoid reloading every request
    if model is not None:
        return

    model_path = "model/land_price_model.pkl"

    if not os.path.exists(model_path):
        print("Model not trained yet")
        return

    model = joblib.load(model_path)

    district_encoder = joblib.load(
        "model/district_encoder.pkl"
    )

    city_encoder = joblib.load(
        "model/city_encoder.pkl"
    )

    road_encoder = joblib.load(
        "model/road_encoder.pkl"
    )

    print("Model artifacts loaded")


# =========================================
# REQUEST BODY
# =========================================

class LandInput(BaseModel):

    district: str
    city: str
    road_access: str
    size: int


# =========================================
# PREDICTION ENDPOINT
# =========================================

@app.post("/predict")
def predict_price(data: LandInput):

    # load model safely
    load_artifacts()

    # model still unavailable
    if model is None:
        return {
            "error": "Model not trained yet"
        }

    try:

        district_encoded = district_encoder.transform(
            [data.district]
        )[0]

        city_encoded = city_encoder.transform(
            [data.city]
        )[0]

        road_encoded = road_encoder.transform(
            [data.road_access]
        )[0]

        input_df = pd.DataFrame([{
            "district": district_encoded,
            "city": city_encoded,
            "road_access": road_encoded,
            "size": data.size
        }])

        prediction = model.predict(input_df)[0]

        return {
            "predicted_price": round(float(prediction), 2)
        }

    except Exception as e:

        return {
            "error": str(e)
        }