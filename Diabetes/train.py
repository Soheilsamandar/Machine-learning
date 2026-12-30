import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import evaluate_classification, plot_decision_boundaries, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

DATASET_PATH = BASE_DIR / "diabetes_clean.csv"
MODEL_PATH = BASE_DIR / "diabetes_model.pkl"

IMG_DIR.mkdir(parents=True, exist_ok=True)


# Load Dataset

df = pd.read_csv(DATASET_PATH)

print("Dataset Preview:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# Split Features and Target

X = df.drop("Diabetes", axis=1)
y = df["Diabetes"].astype(int)


# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


# Train Model

model = RandomForestClassifier(n_estimators=150, random_state=42)

model.fit(X_train, y_train)


# Model Evaluation

accuracy, confusion, predictions = evaluate_classification(
    model, X_test, y_test, labels=["No Diabetes", "Diabetes"]
)

print(f"\nAccuracy: {accuracy * 100:.2f}%")


save_plot("confusion_matrix.jpeg", IMG_DIR)

plt.show()
plt.close()


# Save Model

joblib.dump(model, MODEL_PATH)

print("\nModel Saved Successfully!")


# Decision Boundary Visualization

models = {"Random Forest": model}

plot_decision_boundaries(
    models,
    X_test,
    y_test,
    feature_x="Glucose",
    feature_y="BMI",
    title="Diabetes Prediction - Random Forest",
    x_label="Glucose",
    y_label="BMI",
    class_names=["No Diabetes", "Diabetes"],
)

save_plot("prediction.jpeg", IMG_DIR)

plt.show()
plt.close()
