import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import (
    compare_regression_models,
    plot_model_comparison,
    plot_all_regressions,
    save_plot,
)

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

DATASET_PATH = BASE_DIR / "store_sales.csv"
MODEL_PATH = BASE_DIR / "sales_model.pkl"

IMG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATASET_PATH)
print(df.head())

X = df.drop("Sales", axis=1)
y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
}

best_model, best_name, results = compare_regression_models(models, X_train, X_test, y_train, y_test)
print("\nBest Model:", best_name)

joblib.dump(best_model, MODEL_PATH)

print("\nBest Model Saved!")
print("Model:", best_name)
plot_model_comparison(results)
save_plot("model_comparison.jpeg", IMG_DIR)
plt.show()

all_predictions = {name: model.predict(X_test) for name, model in models.items()}

plot_all_regressions(y_test,all_predictions,x_label="Actual Sales",
                    y_label="Predicted Sales",title="Comparison of Regression Models",)
save_plot("all_regressions.jpeg", IMG_DIR)

plt.show()

