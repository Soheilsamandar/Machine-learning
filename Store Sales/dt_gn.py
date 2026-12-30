import pandas as pd
import random
import matplotlib.pyplot as plt

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import plot_dataset, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
DATASET_PATH = BASE_DIR / "store_sales.csv"

IMG_DIR.mkdir(parents=True, exist_ok=True)

data = []
for i in range(1000):
    customers = random.randint(20, 500)
    price = random.randint(10, 200)
    advertising = random.randint(0, 100)
    discount = random.randint(0, 50)
    stock = random.randint(10, 1000)
    sales = (
        customers * 5
        - price * 2
        + advertising * 10
        + discount * 3
        + stock * 0.5
        + random.randint(-500, 500)
    )
    data.append([customers, price, advertising, discount, stock, sales])
columns = ["Customers", "Price", "Advertising", "Discount", "Stock", "Sales"]
df = pd.DataFrame(data, columns=columns)
df.to_csv(DATASET_PATH, index=False)
print(df.head())
print("\nDataset Created Successfully!")
plot_dataset(df["Customers"], df["Sales"], "Customers", "Sales", "Store Sales Prediction")
save_plot("dataset.jpeg", IMG_DIR)
plt.show()

