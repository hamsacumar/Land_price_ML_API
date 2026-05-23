#Hyperparameter Tuning: find best model settings automatically
from sklearn.model_selection import GridSearchCV
from xgboost import XGBRegressor

def tune_model(X_train, y_train):

    model = XGBRegressor()

    param_grid = {
        "n_estimators": [100, 200, 300],
        "max_depth": [3, 5, 7],
        "learning_rate": [0.01, 0.05, 0.1]
    }

    grid = GridSearchCV(
        estimator=model,
        param_grid=param_grid,
        cv=3,
        scoring="r2",
        verbose=1,
        n_jobs = -1
    )

    grid.fit(X_train, y_train)

    print("Best Params:", grid.best_params_)

    return grid.best_estimator_

