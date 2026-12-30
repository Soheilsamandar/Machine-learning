import pandas as pd
import random
import matplotlib.pyplot as plt

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_dataset, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
DATASET_PATH = BASE_DIR / "employee_salary.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)

data = []
for i in range(1000):
    age = random.randint(20, 60)
    experience = random.randint(0, 35)
    education = random.choice([1, 2, 3])
    skills = random.randint(1, 10)
    working_hours = random.randint(20, 60)
    department = random.choice([1, 2, 3, 4])
    salary = (
        20000
        + experience * 1500
        + education * 10000
        + skills * 3000
        + working_hours * 300
        + department * 5000
        + random.randint(-10000, 10000)
    )
    data.append([age, experience, education, skills, working_hours, department, salary])
columns = [
    "Age",
    "Experience",
    "Education",
    "Skills",
    "Working_Hours",
    "Department",
    "Salary",
]
df = pd.DataFrame(data, columns=columns)
df.to_csv(DATASET_PATH, index=False)
print(df.head())
print("\nDataset Created Successfully!")
plot_dataset(df["Experience"], df["Salary"], "Experience", "Salary", "Employee Salary Prediction")
save_plot("dataset.jpeg", IMG_DIR)
plt.show()
