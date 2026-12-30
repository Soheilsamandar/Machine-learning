import pandas as pd
import joblib
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "diabetes_model.pkl"
model = joblib.load(MODEL_PATH)
print("Diabetes Prediction")
print("-------------------")
pregnancies = int(input("Pregnancies: "))
glucose = int(input("Glucose: "))
bp = int(input("Blood Pressure: "))
skin = int(input("Skin Thickness: "))
insulin = int(input("Insulin: "))
bmi = float(input("BMI: "))
age = int(input("Age: "))
person = pd.DataFrame(
    {
        "Pregnancies": [pregnancies],
        "Glucose": [glucose],
        "BloodPressure": [bp],
        "SkinThickness": [skin],
        "Insulin": [insulin],
        "BMI": [bmi],
        "Age": [age],
    }
)
prediction = model.predict(person)
if prediction[0] == 1:
    print("\nDiabetes: Positive")
else:
    print("\nDiabetes: Negative")
