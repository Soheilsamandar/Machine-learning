# Machine Learning Projects with Python

A collection of practical Machine Learning projects developed with Python and Scikit-learn. This repository is designed for learning, practicing, and understanding Machine Learning concepts through hands-on projects.

## About

This repository contains beginner-friendly Machine Learning projects covering both **Supervised Learning** and **Unsupervised Learning** concepts.

Each project follows a structured workflow:

1. Dataset Generation
2. Data Exploration and Visualization
3. Data Preprocessing
4. Model Training
5. Model Evaluation
6. Prediction

Reusable functions are implemented in a global `utils.py` file to keep the project code clean, organized, and maintainable.

## Projects

| No. | Project | Type |
|---|---|---|
| 01 | House Price Prediction | Regression |
| 02 | Student Performance Prediction | Regression / Classification |
| 03 | Car Price Prediction | Regression |
| 04 | Employee Salary Prediction | Regression |
| 05 | Store Sales Prediction | Regression |
| 06 | Loan Approval Prediction | Classification |
| 07 | Customer Churn Prediction | Classification |
| 08 | Diabetes Prediction | Classification |
| 09 | Iris Flower Classification | Classification |
| 10 | Wine Quality Prediction | Classification / Regression |

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib

## Repository Structure

```text
Machine-learning/
│
├── utils.py
│
├── 1.House Price Prediction/
│   ├── dt_gn.py
│   ├── train.py
│   ├── pr.py
│   └── img/
│
├── 2.Student Performance Prediction/
│   ├── dt_gn.py
│   ├── train.py
│   ├── pr.py
│   └── img/
│
├── 3.Car Price Prediction/
│   ├── dt_gn.py
│   ├── train.py
│   ├── pr.py
│   └── img/
│
└── ...
```

### File Description

- `utils.py`: Contains reusable functions for data visualization, model evaluation, and other common tasks.
- `dt_gn.py`: Generates the dataset.
- `train.py`: Trains and evaluates the Machine Learning model.
- `pr.py`: Loads the trained model and makes predictions.
- `img/`: Stores generated charts and visualizations.

## Installation

Clone the repository:

```bash
git clone https://github.com/Soheilsamandar/Machine-learning.git
```

Navigate to the project directory:

```bash
cd Machine-learning
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib scikit-learn joblib
```

## How to Run

Navigate to any project folder.

**1. Generate the dataset:**

```bash
python dt_gn.py
```

**2. Train the model:**

```bash
python train.py
```

**3. Make predictions:**

```bash
python pr.py
```

## Model Evaluation

Regression projects use evaluation metrics such as:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

Classification projects use:

- Accuracy
- Classification Report
- Confusion Matrix

## Visualization

The projects include visualizations to help understand datasets and model performance, including:

- Dataset Scatter Plots
- Regression Lines
- Actual vs. Predicted Plots
- Residual Visualization
- Confusion Matrices
- Model Evaluation Charts

## Learning Goals

The main goals of this repository are:

- Understand fundamental Machine Learning concepts.
- Practice data generation and preprocessing.
- Learn how to train and evaluate different models.
- Understand regression and classification algorithms.
- Improve Python programming skills through practical projects.
- Build a foundation for more advanced Artificial Intelligence projects.

## Author

**Soheil Samandar**

Computer Engineering Student | Python & Machine Learning

GitHub: [@Soheilsamandar](https://github.com/Soheilsamandar)

---

⭐ If you find this repository useful, consider giving it a star!