import pandas as pd
import joblib
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "loan_model.pkl"
model = joblib.load(MODEL_PATH)
print("Loan Approval Prediction")
print("------------------------")
age = int(input("Age: "))
income = int(input("Income: "))
credit = int(input("Credit Score: "))
loan = int(input("Loan Amount: "))
employment = int(input("Employment Years: "))
married = int(input("Married (0/1): "))
existing = int(input("Existing Loans: "))
new_customer = pd.DataFrame(
    {
        "Age": [age],
        "Income": [income],
        "CreditScore": [credit],
        "LoanAmount": [loan],
        "EmploymentYears": [employment],
        "Married": [married],
        "ExistingLoans": [existing],
    }
)
prediction = model.predict(new_customer)
if prediction[0] == 1:
    print("\nLoan Approved")
else:
    print("\nLoan Rejected")
