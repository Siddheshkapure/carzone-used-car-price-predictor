import json
import joblib
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import TargetEncoder
from core import FEATURES, load_cars

df = load_cars()
X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df.Selling_Price, test_size=0.2, random_state=42)
scores = {}
for name, est in [("Ridge", Ridge()), ("Gradient Boosting", HistGradientBoostingRegressor(
        max_iter=500, learning_rate=0.08, random_state=42))]:
    pre = ColumnTransformer([("text", TargetEncoder(target_type="continuous", random_state=42),
                              FEATURES[:6])], remainder="passthrough")
    model = make_pipeline(pre, est).fit(X_train, np.log(y_train))
    p = np.exp(model.predict(X_test))
    scores[name] = {"r2": r2_score(y_test, p), "mae_lakh": mean_absolute_error(y_test, p),
                    "median_error_pct": float(np.median(abs(p - y_test) / y_test) * 100)}
# `model` is Gradient Boosting, the last one fitted
joblib.dump(model, "model.joblib", compress=3)
with open("metrics.json", "w") as f:
    json.dump(scores, f, indent=2)
print(scores)
