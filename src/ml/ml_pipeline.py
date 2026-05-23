from src.ml.preprocess import preprocess
from src.ml.improve import tune_model
from src.ml.train import train_model
from src.ml.save_model import save_artifacts


# =========================
# PIPELINE FUNCTION
# =========================

def ml_run():

    print("PIPELINE STARTED")

    try:

        # STEP 1: PREPROCESS
        X_train, X_test, y_train, y_test, encoders = preprocess()

        # STEP 2: HYPERPARAMETER TUNING
        best_model = tune_model(X_train, y_train)

        # STEP 3: TRAIN MODEL
        trained_model = train_model(
            best_model,
            X_train,
            X_test,
            y_train,
            y_test
        )

        # STEP 4: SAVE MODEL + ENCODERS
        save_artifacts(
            trained_model,
            encoders["district"],
            encoders["city"],
        )

        print("PIPELINE COMPLETED")

        return True

    except Exception as e:

        print("ML PIPELINE FAILED:", e)

        return False

# =========================
# ENTRY POINT
# =========================

if __name__ == "__main__":
    ml_run()