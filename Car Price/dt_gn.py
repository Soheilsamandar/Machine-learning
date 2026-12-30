import pandas as pd
from random import randint
import random
import matplotlib.pyplot as plt

from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_dataset, save_plot
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "car_price.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)
data = []
for i in range(1000):
    year = randint(2000, 2025)
    mileage = randint(0, 300000)
    engine = randint(1000, 4000)
    horsepower = randint(70, 500)
    cylinders = random.choice([3, 4, 6, 8])
    owners = randint(0, 5)
    gearbox = random.choice([0, 1])
    # 0 = Manual, 1 = Automatic
    price = (
        (year - 1990) * 800
        - mileage * 0.02
        + engine * 15
        + horsepower * 50
        + cylinders * 3000
        - owners * 5000
        + gearbox * 20000
        + randint(-20000, 20000)
    )

    data.append([year, mileage, engine, horsepower, cylinders, owners, gearbox, price])
columns = [
    "Year",
    "Mileage",
    "Engine",
    "Horsepower",
    "Cylinders",
    "Owners",
    "Gearbox",
    "Price",
]
df = pd.DataFrame(data, columns=columns)
df.to_csv(FILE_PATH, index=False)
print(df.head())
print("\nDataset Created Successfully!")
plot_dataset(df["Horsepower"], df["Price"], "Horsepower", "Price", "Car Price Prediction")
save_plot("dataset", IMG_DIR)
plt.show()

