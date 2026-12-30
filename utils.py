"""
utils.py
--------
Reusable functions for Machine Learning projects.

This module includes:
1. Dataset utilities
2. Dataset visualization
3. Regression visualization
4. Regression evaluation and model comparison
5. Model parameters
6. Classification visualization
7. Classification evaluation
"""

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)

# ============================================================
# 1. FILE AND DATASET UTILITIES
# ============================================================


def save_plot(filename, folder, dpi=300):
    """
    Save the current Matplotlib figure.
    Parameters:
        filename (str): Output image filename.
        folder (str): Destination folder.
        dpi (int): Image resolution.
    """
    os.makedirs(folder, exist_ok=True)
    if not filename.lower().endswith((".jpeg", ".jpg", ".png")):
        filename += ".jpeg"
    path = os.path.join(folder, filename)
    plt.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"Chart saved: {path}")


def show_dataset_info(df):
    """
    Display basic information about a dataset.
    """
    print("\nFirst 5 Rows")
    print("-" * 40)
    print(df.head())
    print("\nDataset Information")
    print("-" * 40)
    df.info()
    print("\nDataset Description")
    print("-" * 40)
    print(df.describe())


def clean_numeric_dataset(df, header_column=None):
    """
    Clean a dataset containing numeric columns.

    Removes repeated header rows, converts columns to numeric,
    and removes rows containing missing values.

    Parameters:
        df (DataFrame): Original dataset.
        header_column (str): Column used to detect repeated headers.

    Returns:
        DataFrame: Cleaned dataset.
    """
    df = df.copy()
    if header_column and header_column in df.columns:
        df = df[df[header_column].astype(str).str.strip() != header_column].copy()
    df = df.apply(pd.to_numeric, errors="coerce")
    df = df.dropna().copy()

    return df


# ============================================================
# 2. DATASET VISUALIZATION
# ============================================================


def plot_dataset(x, y, x_label="X", y_label="Y", title="Dataset Visualization"):
    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, alpha=0.6, color="royalblue")
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True, alpha=0.3)


def plot_class_distribution(
    df,
    x_column,
    y_column,
    target_column,
    class_labels=None,
    title="Class Distribution",
    x_label=None,
    y_label=None,
):
    """
    Visualize dataset samples using different colors for each class.

    Parameters:
        df (DataFrame): Dataset.
        x_column (str): Column for the X-axis.
        y_column (str): Column for the Y-axis.
        target_column (str): Target column.
        class_labels (dict): Optional class names.
    """
    plt.figure(figsize=(8, 5))
    classes = sorted(df[target_column].dropna().unique())
    colors = ["red", "green", "blue", "orange", "purple", "brown"]
    for i, class_value in enumerate(classes):
        class_data = df[df[target_column] == class_value]
        # Get the readable class name.
        label = (
            class_labels[class_value]
            if class_labels and class_value in class_labels
            else str(class_value)
        )
        plt.scatter(
            class_data[x_column],
            class_data[y_column],
            color=colors[i % len(colors)],
            alpha=0.6,
            label=label,
        )
    plt.title(title)
    plt.xlabel(x_label or x_column)
    plt.ylabel(y_label or y_column)
    plt.legend()
    plt.grid(True, alpha=0.3)


# ============================================================
# 3. REGRESSION VISUALIZATION
# ============================================================


def plot_regression(X,y,model,feature_name,title="Regression Visualization",
                    x_label=None,y_label="Target",):
    """
    Draw dataset points and a regression line.

    Other features are fixed at their mean values.
    """
    if feature_name not in X.columns:
        raise ValueError(f"{feature_name} is not a column in X.")
    plt.figure(figsize=(10, 6))
    sample = X.sample(n=min(100, len(X)), random_state=42)
    actual_y = y.loc[sample.index]
    plt.scatter(sample[feature_name], actual_y, color="royalblue", alpha=0.5, label="Dataset")
    x_line = np.linspace(X[feature_name].min(), X[feature_name].max(), 100)
    X_line = pd.DataFrame([X.mean()] * len(x_line), columns=X.columns)
    X_line[feature_name] = x_line
    y_line = model.predict(X_line)
    plt.plot(x_line, y_line, color="red", linewidth=2, label="Regression Line")
    plt.title(title)
    plt.xlabel(x_label or feature_name)
    plt.ylabel(y_label)
    plt.legend()
    plt.grid(True, alpha=0.3)


def plot_prediction(
    data,
    x_value,
    predicted_value,
    x_column,
    y_column,
    title="Prediction Visualization",
    x_label=None,
    y_label=None,
):
    plt.figure(figsize=(9, 6))
    plt.scatter(data[x_column], data[y_column], color="royalblue", alpha=0.5, label="Dataset")
    plt.scatter(
        x_value,
        predicted_value,
        color="red",
        s=180,
        marker="X",
        label="Predicted Value",
        zorder=5,
    )
    plt.annotate(
        f"Prediction: {predicted_value:,.2f}",
        (x_value, predicted_value),
        xytext=(10, 10),
        textcoords="offset points",
        fontsize=10,
        color="red",
    )

    plt.title(title)
    plt.xlabel(x_label or x_column)
    plt.ylabel(y_label or y_column)

    plt.legend()
    plt.grid(True, alpha=0.3)


def plot_actual_vs_predicted(y_test, predictions, title="Actual vs Predicted"):
    """
    Compare actual values with predicted values.
    """

    plt.figure(figsize=(8, 5))

    plt.scatter(y_test, predictions, color="royalblue", alpha=0.6, label="Predictions")

    # Find the minimum and maximum values.
    min_value = min(np.min(y_test), np.min(predictions))
    max_value = max(np.max(y_test), np.max(predictions))

    # Perfect prediction reference line.
    plt.plot(
        [min_value, max_value],
        [min_value, max_value],
        color="red",
        linewidth=2,
        label="Perfect Prediction",
    )

    plt.title(title)
    plt.xlabel("Actual Value")
    plt.ylabel("Predicted Value")

    plt.legend()
    plt.grid(True, alpha=0.3)


def plot_all_regressions(
    y_test,
    predictions_dict,
    x_label="Actual",
    y_label="Predicted",
    title="Comparison of Regression Models",
):
    """
    Compare actual and predicted values for multiple models.
    """

    if not predictions_dict:
        raise ValueError("predictions_dict cannot be empty.")

    fig, axes = plt.subplots(
        1, len(predictions_dict), figsize=(6 * len(predictions_dict), 5)
    )

    # Handle a single subplot.
    if len(predictions_dict) == 1:
        axes = [axes]

    for ax, (name, predictions) in zip(axes, predictions_dict.items()):

        ax.scatter(y_test, predictions, color="royalblue", alpha=0.6)

        min_value = min(np.min(y_test), np.min(predictions))
        max_value = max(np.max(y_test), np.max(predictions))

        # Reference line for perfect predictions.
        ax.plot(
            [min_value, max_value],
            [min_value, max_value],
            color="red",
            linestyle="--",
            linewidth=2,
        )

        ax.set_title(name)
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.grid(True, alpha=0.3)

    fig.suptitle(title, fontsize=15)
    fig.tight_layout()


# ============================================================
# 4. REGRESSION MODEL EVALUATION
# ============================================================


def evaluate_regression(y_test, predictions):
    """
    Calculate and display regression evaluation metrics.

    Metrics:
        MAE
        MSE
        R2 Score

    Returns:
        mae, mse, r2
    """

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    print("\nModel Evaluation")
    print("-" * 40)

    print(f"MAE : {mae:.2f}")
    print(f"MSE : {mse:.2f}")
    print(f"R2  : {r2:.4f}")

    metrics = ["MAE", "MSE", "R2"]
    values = [mae, mse, r2]

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    # Draw each evaluation metric.
    for ax, metric, value in zip(axes, metrics, values):

        ax.bar(metric, value, color="royalblue", width=0.6)

        ax.set_title(metric)
        ax.set_ylabel("Score")
        ax.grid(axis="y", alpha=0.3)

        ax.text(
            0, value, f"{value:.2f}", ha="center", va="bottom" if value >= 0 else "top"
        )

    plt.tight_layout()

    return mae, mse, r2


def compare_regression_models(models, X_train, X_test, y_train, y_test):
    """
    Train and compare multiple regression models.

    The model with the highest R2 score is selected.

    Returns:
        best_model
        best_name
        results
    """

    if not models:
        raise ValueError("models cannot be empty.")

    results = []

    best_model = None
    best_name = None
    best_score = float("-inf")

    print("\nModel Comparison")
    print("-" * 40)

    # Train and evaluate each model.
    for name, model in models.items():

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        mse = mean_squared_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)

        print(f"\nModel: {name}")
        print(f"MAE: {mae:.2f}")
        print(f"MSE: {mse:.2f}")
        print(f"R2 Score: {r2:.4f}")

        results.append({"name": name, "model": model, "mae": mae, "mse": mse, "r2": r2})

        # Select the best model based on R2.
        if r2 > best_score:

            best_score = r2
            best_model = model
            best_name = name

    print("\nBest Model:", best_name)
    print(f"Best R2 Score: {best_score:.4f}")

    return best_model, best_name, results


def plot_model_comparison(results):
    """
    Compare regression models using MAE, MSE and R2.
    """

    if not results:
        raise ValueError("results cannot be empty.")

    names = [item["name"] for item in results]

    metrics = [
        ("MAE", [item["mae"] for item in results]),
        ("MSE", [item["mse"] for item in results]),
        ("R2 Score", [item["r2"] for item in results]),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # Create one chart for each metric.
    for ax, (metric_name, values) in zip(axes, metrics):

        bars = ax.bar(names, values, color="royalblue", width=0.6)

        ax.set_title(metric_name)
        ax.tick_params(axis="x", rotation=25)
        ax.grid(axis="y", alpha=0.3)

        # Display metric values above the bars.
        for bar, value in zip(bars, values):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{value:.2f}",
                ha="center",
                va="bottom" if value >= 0 else "top",
                fontsize=9,
            )

    plt.tight_layout()


# ============================================================
# 5. MODEL PARAMETERS
# ============================================================


def show_model_parameters(model, feature_names):
    """
    Display model coefficients or feature importances.
    """

    print("\nModel Parameters")
    print("-" * 40)

    # Linear models usually provide coefficients.
    if hasattr(model, "coef_"):

        print("Coefficients:")

        coefficients = np.asarray(model.coef_).ravel()

        for feature, value in zip(feature_names, coefficients):
            print(f"{feature}: {value:.2f}")

        if hasattr(model, "intercept_"):
            print("\nIntercept:")
            print(np.asarray(model.intercept_).round(2))

    # Tree-based models usually provide feature importances.
    elif hasattr(model, "feature_importances_"):

        print("Feature Importances:")

        for feature, value in zip(feature_names, model.feature_importances_):
            print(f"{feature}: {value:.4f}")

    else:
        print("This model does not provide coefficients " "or feature importances.")


# ============================================================
# 6. CLASSIFICATION VISUALIZATION
# ============================================================


def plot_classification(x, y, X, model, feature_name, title="Classification Visualization", x_label=None):
    """
    Visualize binary classification data and prediction probability.

    Requires a model that supports predict_proba().
    """

    if not hasattr(model, "predict_proba"):
        raise ValueError("The model must support predict_proba().")

    plt.figure(figsize=(8, 5))

    # Display actual class 0.
    plt.scatter(x[y == 0], y[y == 0], color="red", label="Class 0", alpha=0.6)

    # Display actual class 1.
    plt.scatter(x[y == 1], y[y == 1], color="green", label="Class 1", alpha=0.6)

    # Generate values for the probability curve.
    x_line = np.linspace(X[feature_name].min(), X[feature_name].max(), 100)

    # Keep other features at their mean values.
    X_line = pd.DataFrame(np.tile(X.mean().values, (len(x_line), 1)), columns=X.columns)

    X_line[feature_name] = x_line

    probabilities = model.predict_proba(X_line)[:, 1]

    plt.plot(
        x_line, probabilities, color="blue", linewidth=2, label="Prediction Probability"
    )

    # Standard binary classification threshold.
    plt.axhline(0.5, color="black", linestyle="--", label="Decision Threshold")

    plt.title(title)
    plt.xlabel(x_label or feature_name)
    plt.ylabel("Probability / Result")

    plt.yticks([0, 0.5, 1], ["Class 0", "0.5", "Class 1"])

    plt.legend()
    plt.grid(True, alpha=0.3)


def plot_classification_prediction(probabilities, labels=None, title="Prediction Probabilities"):
    """
    Display the predicted probability of each class.
    """

    if labels is None:
        labels = [f"Class {i}" for i in range(len(probabilities))]
    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, probabilities, color="royalblue", width=0.6)
    plt.title(title)
    plt.xlabel("Class")
    plt.ylabel("Probability")
    plt.ylim(0, 1)
    plt.grid(axis="y", alpha=0.3)
    for bar, value in zip(bars, probabilities):
        plt.text(bar.get_x() + bar.get_width() / 2,value + 0.02,f"{value * 100:.1f}%",ha="center")


def plot_decision_boundaries(
    models,
    X_test,
    y_test,
    feature_x,
    feature_y,
    title="Classification Model Comparison",
    x_label=None,
    y_label=None,
    class_names=None,
):
    """
    Plot decision regions for binary and multiclass classifiers.

    Only feature_x and feature_y vary across the chart.
    Other features are fixed at their mean values.
    """
    if not models:
        raise ValueError("models cannot be empty.")
    if feature_x not in X_test.columns or feature_y not in X_test.columns:
        raise ValueError("Selected features must exist in X_test.")
    classes = np.sort(pd.Series(y_test).unique())

    palette = plt.get_cmap("Set2").colors
    class_colors = [palette[i % len(palette)] for i in range(len(classes))]
    class_to_index = {class_value: i for i, class_value in enumerate(classes)}
    fig, axes = plt.subplots(1, len(models), figsize=(6 * len(models), 5))
    if len(models) == 1:
        axes = [axes]
    x_min = X_test[feature_x].min() - 0.5
    x_max = X_test[feature_x].max() + 0.5
    y_min = X_test[feature_y].min() - 0.5
    y_max = X_test[feature_y].max() + 0.5
    xx, yy = np.meshgrid(np.linspace(x_min, x_max, 150), np.linspace(y_min, y_max, 150))

    grid = pd.DataFrame(np.tile(X_test.mean().values, (xx.size, 1)), columns=X_test.columns)
    grid[feature_x] = xx.ravel()
    grid[feature_y] = yy.ravel()
    levels = np.arange(len(classes) + 1) - 0.5
    for ax, (name, model) in zip(axes, models.items()):
        predictions = model.predict(grid)
        encoded_predictions = np.array(
            [class_to_index[value] for value in predictions]
        ).reshape(xx.shape)
        ax.contourf(
            xx, yy, encoded_predictions, levels=levels, colors=class_colors, alpha=0.35
        )
        y_values = np.asarray(y_test)
        for i, class_value in enumerate(classes):
            mask = y_values == class_value
            label = (
                class_names[i]
                if class_names and i < len(class_names)
                else str(class_value)
            )
            ax.scatter(
                X_test.loc[mask, feature_x],
                X_test.loc[mask, feature_y],
                color=class_colors[i],
                edgecolors="black",
                alpha=0.8,
                label=label,
            )
        ax.set_title(name)
        ax.set_xlabel(x_label or feature_x)
        ax.set_ylabel(y_label or feature_y)
        ax.grid(True)
    from matplotlib.lines import Line2D
    handles = []
    for i, class_value in enumerate(classes):
        label = (class_names[i] if class_names and i < len(class_names) else str(class_value))
        handles.append(
            Line2D(
                [0],
                [0],
                marker="o",
                color="w",
                markerfacecolor=class_colors[i],
                markeredgecolor="black",
                label=label,
                markersize=8,
            )
        )
    fig.legend(handles=handles, loc="upper right")
    fig.suptitle(title, fontsize=15)
    fig.tight_layout()


def plot_classification_sample(
    df,
    x_column,
    y_column,
    target_column,
    class_labels,
    new_x,
    new_y,
    predicted_label,
    title="Classification Prediction",
    x_label=None,
    y_label=None,
):
    """
    Plot dataset classes and highlight a new sample.

    The new sample is displayed with its predicted class.
    """

    plt.figure(figsize=(10, 7))

    # Draw the existing dataset classes.
    for class_value, class_name in class_labels.items():

        subset = df[df[target_column] == class_value]

        plt.scatter(
            subset[x_column], subset[y_column], label=class_name, alpha=0.6, s=45
        )

    # Highlight the new sample.
    plt.scatter(
        new_x,
        new_y,
        color="red",
        marker="X",
        s=250,
        edgecolors="black",
        linewidths=1.5,
        label="New Sample",
        zorder=5,
    )

    # Display the predicted class.
    plt.annotate(
        f"Predicted: {predicted_label}",
        (new_x, new_y),
        xytext=(12, 12),
        textcoords="offset points",
        fontsize=11,
        fontweight="bold",
        color="red",
    )

    plt.title(title)
    plt.xlabel(x_label or x_column)
    plt.ylabel(y_label or y_column)

    plt.legend()
    plt.grid(True)


# ============================================================
# 7. CLASSIFICATION MODEL EVALUATION
# ============================================================


def evaluate_classification(model, X_test, y_test, labels=None):
    """
    Calculate classification metrics and draw a confusion matrix.

    Returns:
        accuracy
        confusion matrix
        predictions
    """

    # Generate predictions.
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nClassification Evaluation")
    print("-" * 40)

    print(f"Accuracy: {accuracy * 100:.2f}%")

    # Determine the class order from the test data.
    class_values = np.sort(pd.Series(y_test).unique())

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            labels=class_values,
            target_names=labels,
            zero_division=0,
        )
    )

    # Calculate confusion matrix.
    cm = confusion_matrix(y_test, predictions, labels=class_values)

    print("\nConfusion Matrix:")
    print(cm)

    # Use readable labels when provided.
    display_labels = (
        labels if labels is not None else [str(value) for value in class_values]
    )

    plt.figure(figsize=(7, 5))

    plt.imshow(cm, interpolation="nearest", cmap="Blues")

    plt.title("Confusion Matrix")
    plt.colorbar()

    positions = np.arange(len(display_labels))

    plt.xticks(positions, display_labels, rotation=25)
    plt.yticks(positions, display_labels)

    plt.xlabel("Predicted Label")
    plt.ylabel("Actual Label")

    threshold = cm.max() / 2 if cm.size else 0

    # Display the number of predictions in each cell.
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):

            plt.text(
                j,
                i,
                str(cm[i, j]),
                ha="center",
                va="center",
                color=("white" if cm[i, j] > threshold else "black"),
            )

    plt.tight_layout()

    return accuracy, cm, predictions


def plot_regression_residuals(
    X,
    y,
    model,
    feature_name,
    title="Regression Residuals",
    x_label=None,
    y_label="Target",
    max_points=20,
):
    """
    نمایش دیتاست، خط رگرسیون و فاصله نقاط از خط (Residuals).
    """

    import numpy as np
    import matplotlib.pyplot as plt

    # مرتب‌سازی داده‌ها بر اساس ویژگی انتخاب‌شده
    data = X.copy()
    data["_target"] = y.values if hasattr(y, "values") else y

    data = data.sort_values(feature_name)

    x = data[feature_name].values
    actual = data["_target"].values

    # ثابت نگه داشتن سایر ویژگی‌ها روی میانگین
    X_plot = data.drop(columns="_target").copy()

    for column in X_plot.columns:
        if column != feature_name:
            X_plot[column] = X_plot[column].mean()

    # پیش‌بینی مدل
    predicted = model.predict(X_plot)

    # رسم نمودار
    plt.figure(figsize=(11, 7))

    # نقاط واقعی
    plt.scatter(x, actual, color="royalblue", alpha=0.7, label="Actual Data")

    # خط رگرسیون
    plt.plot(x, predicted, color="red", linewidth=2.5, label="Regression Line")

    # نمایش فاصله نقاط از خط
    step = max(1, len(x) // max_points)

    for i in range(0, len(x), step):

        # خط عمودی فاصله
        plt.plot(
            [x[i], x[i]],
            [actual[i], predicted[i]],
            color="gray",
            linestyle="--",
            linewidth=1,
        )

        # مقدار فاصله
        residual = actual[i] - predicted[i]

        plt.text(
            x[i],
            (actual[i] + predicted[i]) / 2,
            f"{abs(residual):.1f}",
            fontsize=8,
            color="black",
        )

    plt.title(title)
    plt.xlabel(x_label if x_label else feature_name)
    plt.ylabel(y_label)

    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
