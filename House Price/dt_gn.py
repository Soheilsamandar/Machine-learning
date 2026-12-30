import pandas as pd
from random import randint
from pathlib import Path
import sys
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_dataset, save_plot,show_dataset_info

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "house_price.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)

rows = []
for i in range(1000):
    area = randint(50, 3000)
    bedrooms = randint(1, 6)
    bathrooms = randint(1, 4)
    age = randint(0, 30)
    garage = randint(0, 2)
    floor = randint(1, 10)
    distance = randint(1, 25)
    price = (
        area * 3500
        + bedrooms * 2500
        + bathrooms * 18000
        + garage * 12000
        + floor * 3000
        - age * 1800
        - distance * 5000
        + randint(-25000, 25000)
    )
    rows.append([area, bedrooms, bathrooms, age, garage, floor, distance, price])
columns = [
    "Area",
    "Bedrooms",
    "Bathrooms",
    "Age",
    "Garage",
    "Floor",
    "Distance",
    "Price",]
df = pd.DataFrame(rows, columns=columns)
df.to_csv(FILE_PATH, index=False)
print("\nDataset Created Successfully!")


plot_dataset(df["Area"],df["Price"],x_label="Area (m²)",y_label="Price",title="House Area vs Price")
save_plot("dataset", IMG_DIR)
plt.show()
plt.close()
