import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# Import Shared Utils
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import (
    compare_regression_models,
    plot_model_comparison,
    plot_actual_vs_predicted,
    save_plot,
)

# Paths
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "car_price.csv"
MODEL_PATH = BASE_DIR / "car_price_model.pkl"

IMG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(FILE_PATH)
print("\nFirst 5 Rows")
print(df.head())
X = df.drop("Price", axis=1)
y = df["Price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# Create Models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
}
best_model, best_name, results = compare_regression_models(models, X_train, X_test, y_train, y_test)
plot_model_comparison(results)
save_plot("evaluations", IMG_DIR)
plt.show()
plt.close()
predictions = best_model.predict(X_test)
plot_actual_vs_predicted(y_test, predictions, title=f"Car Price Prediction - {best_name}")
save_plot("train", IMG_DIR)
plt.show()
plt.close()
joblib.dump(best_model, MODEL_PATH)

print("\nBest Model Saved Successfully!")
print("Model:", best_name)
