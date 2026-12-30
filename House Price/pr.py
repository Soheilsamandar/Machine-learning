import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import plot_prediction, save_plot


BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "house_price.csv"
MODEL_PATH = BASE_DIR / "house_model.pkl"



model = joblib.load(MODEL_PATH)
df = pd.read_csv(FILE_PATH)

print("House Price Prediction")
print("------------------------------")

area = float(input("Area (m²): "))
bedrooms = int(input("Bedrooms: "))
bathrooms = int(input("Bathrooms: "))
age = int(input("Age: "))
garage = int(input("Garage: "))
floor = int(input("Floor: "))
distance = float(input("Distance from city center (km): "))
house = pd.DataFrame(
    {
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Age": [age],
        "Garage": [garage],
        "Floor": [floor],
        "Distance": [distance],
    }
)

predicted_price = model.predict(house)[0]
print("\nPredicted House Price:")
print(f"{predicted_price:,.2f}")
plot_prediction(df,area,predicted_price,x_column="Area",y_column="Price",title="House Price Prediction",x_label="Area (m²)",y_label="Price")
save_plot("pr", IMG_DIR)
plt.show()
plt.close()
