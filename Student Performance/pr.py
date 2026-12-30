import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
import sys

# Import Shared Utils
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils import plot_classification_prediction, save_plot

# Paths
BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
MODEL_PATH = BASE_DIR / "student_model.pkl"

model = joblib.load(MODEL_PATH)

print("Student Performance Prediction")
print("--------------------------------")
study_hours = float(input("Study Hours: "))
attendance = float(input("Attendance (%): "))
midterm_score = float(input("Midterm Score: "))
homework = float(input("Homework Score: "))
sleep_hours = float(input("Sleep Hours: "))
student = pd.DataFrame(
    {
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Midterm_Score": [midterm_score],
        "Homework": [homework],
        "Sleep_Hours": [sleep_hours],
    }
)
prediction = model.predict(student)[0]
probabilities = model.predict_proba(student)[0]
class_names = {0: "Fail", 1: "Pass"}
predicted_label = class_names[prediction]
print("\nPrediction Result")
print("-------------------------")
print(f"Student Result: {predicted_label}")

print("\nPrediction Probabilities:")

for class_id, probability in zip(model.classes_, probabilities):
    print(f"{class_names[class_id]}: " f"{probability * 100:.2f}%")

plot_classification_prediction(probabilities,
    labels=[class_names[class_id] for class_id in model.classes_],
    title="Student Result Prediction",)
save_plot("pr", IMG_DIR)
plt.show()
plt.close()
