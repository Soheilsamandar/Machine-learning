import pandas as pd
import joblib
from pathlib import Path
# Paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "car_price_model.pkl"
# Load Model
model = joblib.load(MODEL_PATH)
# Get User Input
print("Car Price Prediction")
print("--------------------")

year = int(input("Car Year: "))
mileage = int(input("Mileage: "))
engine = int(input("Engine Size: "))
horsepower = int(input("Horsepower: "))
cylinders = int(input("Cylinders: "))
owners = int(input("Previous Owners: "))
gearbox = int(input("Gearbox (0 Manual / 1 Automatic): "))
# Create DataFrame
car = pd.DataFrame(
    {
        "Year": [year],
        "Mileage": [mileage],
        "Engine": [engine],
        "Horsepower": [horsepower],
        "Cylinders": [cylinders],
        "Owners": [owners],
        "Gearbox": [gearbox],
    }
)

# Predict Price
price = model.predict(car)
print("\nPredicted Price:")
print(f"{price[0]:,.2f}")
