import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import evaluate_classification, plot_decision_boundaries, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

DATASET_PATH = BASE_DIR / "iris_dataset.csv"
MODEL_PATH = BASE_DIR / "iris_model.pkl"
IMG_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATASET_PATH)
print(df.head())
X = df.drop("Species", axis=1)
y = df["Species"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = Pipeline([("scaler", StandardScaler()), ("knn", KNeighborsClassifier(n_neighbors=5))])
model.fit(X_train, y_train)
accuracy, confusion, predictions = evaluate_classification(model, X_test, y_test, labels=["Setosa", "Versicolor", "Virginica"])
print(f"\nAccuracy: {accuracy * 100:.2f}%")
save_plot("confusion_matrix.jpeg", IMG_DIR)
plt.show()
joblib.dump(model, MODEL_PATH)
print("\nModel Saved Successfully!")
models = {"KNN": model}
plot_decision_boundaries(
    models,
    X_test,
    y_test,
    feature_x="PetalLength",
    feature_y="PetalWidth",
    title="Iris Flower Classification - KNN",
    x_label="Petal Length (cm)",
    y_label="Petal Width (cm)",
    class_names=["Setosa", "Versicolor", "Virginica"],
)

save_plot("prediction.jpeg", IMG_DIR)
plt.show()
plt.close()
