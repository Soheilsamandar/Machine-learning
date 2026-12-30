import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import clean_numeric_dataset, plot_class_distribution, save_plot
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
DATASET_PATH = BASE_DIR / "diabetes_dataset.csv"
CLEAN_DATASET_PATH = BASE_DIR / "diabetes_clean.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATASET_PATH)
df = clean_numeric_dataset(df, header_column="Pregnancies")
df["Diabetes"] = df["Diabetes"].astype(int)
df.to_csv(CLEAN_DATASET_PATH, index=False)
print("Dataset Preview:")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Types:")
print(df.dtypes)
plot_class_distribution(
    df,
    x_column="Glucose",
    y_column="BMI",
    target_column="Diabetes",
    class_labels={0: "No Diabetes", 1: "Diabetes"},
    title="Diabetes Dataset",
    x_label="Glucose",
    y_label="BMI",
)
save_plot("dataset.jpeg", IMG_DIR)
plt.show()

