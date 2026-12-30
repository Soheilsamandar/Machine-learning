import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_classification_sample, save_plot
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
MODEL_PATH = BASE_DIR / "iris_model.pkl"
DATASET_PATH = BASE_DIR / "iris_dataset.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)

model = joblib.load(MODEL_PATH)
species_names = {0: "Setosa", 1: "Versicolor", 2: "Virginica"}
print("Iris Flower Classification")
print("--------------------------")
sepal_length = float(input("Sepal Length: "))
sepal_width = float(input("Sepal Width: "))
petal_length = float(input("Petal Length: "))
petal_width = float(input("Petal Width: "))
flower = pd.DataFrame(
    {
        "SepalLength": [sepal_length],
        "SepalWidth": [sepal_width],
        "PetalLength": [petal_length],
        "PetalWidth": [petal_width],
    }
)
prediction = model.predict(flower)
predicted_flower = species_names[int(prediction[0])]
print("\nPredicted Flower:", predicted_flower)
df = pd.read_csv(DATASET_PATH)
plot_classification_sample(
    df,
    x_column="PetalLength",
    y_column="PetalWidth",
    target_column="Species",
    class_labels=species_names,
    new_x=petal_length,
    new_y=petal_width,
    predicted_label=predicted_flower,
    title="Iris Flower Prediction - KNN",
    x_label="Petal Length (cm)",
    y_label="Petal Width (cm)",
)
save_plot("new_prediction.jpeg", IMG_DIR)
plt.show()

