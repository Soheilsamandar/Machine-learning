import pandas as pd
import random
import matplotlib.pyplot as plt

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import plot_class_distribution, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
DATASET_PATH = BASE_DIR / "loan_dataset.csv"

IMG_DIR.mkdir(parents=True, exist_ok=True)


data = []

for i in range(2000):

    age = random.randint(18, 65)
    income = random.randint(15000, 120000)
    credit_score = random.randint(300, 850)
    loan_amount = random.randint(5000, 80000)
    employment = random.randint(0, 35)
    married = random.randint(0, 1)
    existing_loans = random.randint(0, 5)

    score = 0

    if income > 40000:
        score += 1

    if credit_score > 650:
        score += 1

    if employment > 3:
        score += 1

    if existing_loans < 2:
        score += 1

    if loan_amount < income * 0.7:
        score += 1

    status = 1 if score >= 4 else 0

    data.append(
        [
            age,
            income,
            credit_score,
            loan_amount,
            employment,
            married,
            existing_loans,
            status,
        ]
    )


columns = [
    "Age",
    "Income",
    "CreditScore",
    "LoanAmount",
    "EmploymentYears",
    "Married",
    "ExistingLoans",
    "LoanStatus",
]

df = pd.DataFrame(data, columns=columns)
df.to_csv(DATASET_PATH, index=False)
print(df.head())
print("\nDataset Created Successfully!")
# Loan Approval Dataset Visualization
plot_class_distribution(
    df,
    x_column="Income",
    y_column="CreditScore",
    target_column="LoanStatus",
    class_labels={0: "Rejected", 1: "Approved"},
    title="Loan Approval Dataset",
    x_label="Income",
    y_label="Credit Score",
)

save_plot("dataset.jpeg", IMG_DIR)

plt.show()
plt.close()
