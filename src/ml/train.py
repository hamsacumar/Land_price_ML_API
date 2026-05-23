from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def train_model(model,X_train, X_test, y_train, y_test):
    # This is a manually configured XGBoost model(baseline model).
    # It means:
    #
    # 👉 “I am telling the model how to learn”
    #
    # model = XGBRegressor(
    #     n_estimators=300,
    #     learning_rate=0.05,
    #     max_depth=6,
    #     subsample=0.8,
    #     colsample_bytree=0.8
    # )
    #
    # | Parameter            | Meaning |
    # | -------------------- | -------------------------------- |
    # | n_estimators = 300 | number of trees(learning power) |
    # | learning_rate = 0.05 | how fast model learns |
    # | max_depth = 6 | how complex each tree is |
    # | subsample = 0.8 | uses 80 % data per tree |
    # | colsample_bytree = 0.8 | uses 80 % features per tree |
    #
    # instead of:
    #
    # 👉 “Let GridSearchCV find the best settings”


    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5
    r2 = r2_score(y_test, predictions)

    print("MAE:", mae)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    return model