import pandas as pd
import random
import matplotlib.pyplot as plt

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import plot_dataset, plot_class_distribution, save_plot

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "student_performance.csv"
IMG_DIR.mkdir(parents=True, exist_ok=True)


data = []
for i in range(1000):

    study_hours = random.randint(1, 10)
    attendance = random.randint(50, 100)
    midterm_score = random.randint(0, 20)
    homework = random.randint(0, 20)
    sleep_hours = random.randint(4, 10)

    score = (
        study_hours * 2
        + attendance * 0.05
        + midterm_score * 2
        + homework * 1.5
        + sleep_hours * 0.5
    )
    result = 1 if score >= 45 else 0
    data.append(
        [study_hours, attendance, midterm_score, homework, sleep_hours, score, result]
    )
# Create DataFrame
columns = [
    "Study_Hours",
    "Attendance",
    "Midterm_Score",
    "Homework",
    "Sleep_Hours",
    "Score",
    "Result",
]
df = pd.DataFrame(data, columns=columns)
df.to_csv(FILE_PATH, index=False)
print("\nDataset Created Successfully!")
print(df.head())
plot_class_distribution(
    df,
    x_column="Study_Hours",
    y_column="Score",
    target_column="Result",
    class_labels={0: "Fail", 1: "Pass"},
    title="Student Pass and Fail Distribution",
    x_label="Study Hours",
    y_label="Score",
)
save_plot("dataset", IMG_DIR)
plt.show()
plt.close()
