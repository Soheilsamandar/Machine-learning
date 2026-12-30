import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Import Shared Utils
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import show_dataset_info,plot_classification,evaluate_classification,save_plot
# Paths
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "student_performance.csv"
MODEL_PATH = BASE_DIR / "student_model.pkl"

df = pd.read_csv(FILE_PATH)
show_dataset_info(df)
X = df.drop(["Result", "Score"], axis=1)
y = df["Result"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print("\nModel Trained Successfully!")
plot_classification(
    x=X["Study_Hours"],
    y=y,
    X=X,
    model=model,
    feature_name="Study_Hours",
    title="Student Classification",
    x_label="Study Hours",
)
save_plot("train", IMG_DIR)
plt.show()
plt.close()
evaluate_classification(model, X_test, y_test, labels=["Fail", "Pass"])
save_plot("evaluations", IMG_DIR)
plt.show()
plt.close()
joblib.dump(model, MODEL_PATH)
print("\nModel Saved Successfully!")



