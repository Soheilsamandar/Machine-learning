import pandas as pd
import joblib
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "sales_model.pkl"
model = joblib.load(MODEL_PATH)
print("=" * 40)
print("STORE SALES PREDICTION")
print("=" * 40)

customers = int(input("Number of Customers: "))
price = float(input("Product Price: "))
advertising = float(input("Advertising Budget: "))
discount = float(input("Discount (%): "))
stock = int(input("Stock: "))

new_data = pd.DataFrame(
    {
        "Customers": [customers],
        "Price": [price],
        "Advertising": [advertising],
        "Discount": [discount],
        "Stock": [stock],
    }
)
prediction = model.predict(new_data)
print("\nPredicted Sales:")
print(round(prediction[0], 2))
