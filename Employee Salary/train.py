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

from utils import compare_regression_models,plot_model_comparison,plot_actual_vs_predicted,save_plot
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

DATASET_PATH = BASE_DIR / "employee_salary.csv"
MODEL_PATH = BASE_DIR / "salary_model.pkl"

IMG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATASET_PATH)
print(df.head())
X = df.drop("Salary", axis=1)
y = df["Salary"]


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
}

best_model, best_name, results = compare_regression_models(models, X_train, X_test, y_train, y_test)
joblib.dump(best_model, MODEL_PATH)
print("\nBest Model:", best_name)
print("Best Model Saved Successfully!")
plot_model_comparison(results)
save_plot("model_comparison.jpeg", IMG_DIR)
plt.show()
plt.close()
predictions = best_model.predict(X_test)
plot_actual_vs_predicted(y_test, predictions, title="Employee Salary Prediction")
save_plot("actual_vs_predicted.jpeg", IMG_DIR)

plt.show()
plt.close()
