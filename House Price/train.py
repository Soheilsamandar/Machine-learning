import pandas as pd
import joblib
import matplotlib.pyplot as plt
from pathlib import Path
import sys
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils import (show_dataset_info,plot_regression,evaluate_regression,show_model_parameters,save_plot)

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"
FILE_PATH = BASE_DIR / "house_price.csv"
MODEL_PATH = BASE_DIR / "house_model.pkl"

df = pd.read_csv(FILE_PATH)
show_dataset_info(df)
X = df.drop("Price", axis=1)
y = df["Price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
print("\nModel Trained Successfully!")
predictions = model.predict(X_test)
evaluate_regression(y_test, predictions)
save_plot("evaluations", IMG_DIR)
plt.show()
plt.close()
show_model_parameters(model, X.columns)
plot_regression(X_test,y_test,model,feature_name="Area",title="House Price Prediction",x_label="Area (m²)",y_label="Price",)
save_plot("train", IMG_DIR)
plt.show()
plt.close()

joblib.dump(model, MODEL_PATH)

print("\nModel Saved Successfully!")
