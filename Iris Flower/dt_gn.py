import pandas as pd
import random
import matplotlib.pyplot as plt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_class_distribution, save_plot
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
DATASET_PATH = BASE_DIR / "iris_dataset.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)
random.seed(42)
data = []
classes = [0, 1, 2]
for i in range(600):
    flower = random.choice(classes)
    if flower == 0:
        sepal_length = round(random.uniform(4.5, 5.8), 2)
        sepal_width = round(random.uniform(3.0, 4.2), 2)
        petal_length = round(random.uniform(1.0, 1.9), 2)
        petal_width = round(random.uniform(0.1, 0.6), 2)
    elif flower == 1:
        sepal_length = round(random.uniform(5.5, 7.0), 2)
        sepal_width = round(random.uniform(2.0, 3.5), 2)
        petal_length = round(random.uniform(3.0, 5.0), 2)
        petal_width = round(random.uniform(0.8, 1.8), 2)
    else:
        sepal_length = round(random.uniform(6.0, 8.0), 2)
        sepal_width = round(random.uniform(2.5, 3.8), 2)
        petal_length = round(random.uniform(5.0, 7.0), 2)
        petal_width = round(random.uniform(1.5, 2.8), 2)
    data.append([sepal_length, sepal_width, petal_length, petal_width, flower])
columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]
df = pd.DataFrame(data, columns=columns)
df.to_csv(DATASET_PATH, index=False)
print(df.head())
print("\nDataset Created Successfully!")
species_names = {0: "Setosa", 1: "Versicolor", 2: "Virginica"}
plot_class_distribution(
    df,
    x_column="PetalLength",
    y_column="PetalWidth",
    target_column="Species",
    class_labels=species_names,
    title="Iris Flower Dataset",
    x_label="Petal Length (cm)",
    y_label="Petal Width (cm)",
)
save_plot("dataset.jpeg", IMG_DIR)
plt.show()

