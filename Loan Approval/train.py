import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import evaluate_classification, plot_decision_boundaries, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

DATASET_PATH = BASE_DIR / "loan_dataset.csv"
MODEL_PATH = BASE_DIR / "loan_model.pkl"

IMG_DIR.mkdir(parents=True, exist_ok=True)


# Load Dataset

df = pd.read_csv(DATASET_PATH)

print(df.head())


# Split Features and Target

X = df.drop("LoanStatus", axis=1)
y = df["LoanStatus"]


# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Models

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=2000)
    ),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
}


# Train and Evaluate Models

best_model = None
best_name = None
best_score = float("-inf")

for name, model in models.items():

    print("\nModel:", name)

    model.fit(X_train, y_train)

    accuracy, confusion, predictions = evaluate_classification(
        model, X_test, y_test, labels=["Rejected", "Approved"]
    )

    print("Accuracy:", accuracy * 100, "%")

    if accuracy > best_score:

        best_score = accuracy
        best_model = model
        best_name = name


# Save Best Model

joblib.dump(best_model, MODEL_PATH)

print("\nBest Model Saved!")
print("Best Model:", best_name)
print("Best Accuracy:", best_score * 100, "%")


# Decision Boundary Visualization

plot_decision_boundaries(
    models,
    X_test,
    y_test,
    feature_x="Income",
    feature_y="CreditScore",
    title="Loan Approval - Model Comparison",
    x_label="Income",
    y_label="Credit Score",
    class_names=["Rejected", "Approved"],
)

save_plot("model_comparison.jpeg", IMG_DIR)
plt.show()
plt.close()
