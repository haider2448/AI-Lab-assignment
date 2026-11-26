"""
Practical Assignment 4: Classification Models
SVM, Decision Tree, KNN and Gaussian Naive Bayes on the Iris dataset.
Metrics: accuracy, weighted precision / recall / F1-score, log loss,
classification reports and confusion matrices.

Name: Haider Shikalgar
"""
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    log_loss, classification_report, confusion_matrix
)

RANDOM_STATE = 42

# 1-2. Load the dataset and separate features / target
iris = load_iris()
X, y = iris.data, iris.target
class_names = iris.target_names

# 3. Stratified 75:25 split (112 train / 38 test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

# 4. Standardisation (fitted on training data only) for SVM and KNN
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 5. Models (Decision Tree and Naive Bayes use unscaled data)
models = {
    "SVM": (SVC(kernel="rbf", probability=True, random_state=RANDOM_STATE), True),
    "Decision Tree": (DecisionTreeClassifier(random_state=RANDOM_STATE), False),
    "KNN (k=5)": (KNeighborsClassifier(n_neighbors=5), True),
    "Naive Bayes": (GaussianNB(), False),
}

rows = []
reports = {}
matrices = {}

for name, (model, needs_scaling) in models.items():
    Xtr = X_train_scaled if needs_scaling else X_train
    Xte = X_test_scaled if needs_scaling else X_test

    model.fit(Xtr, y_train)

    # 6. Predictions and probabilities
    y_pred = model.predict(Xte)
    y_prob = model.predict_proba(Xte)

    # 7. Metrics
    rows.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision (weighted)": precision_score(y_test, y_pred, average="weighted"),
        "Recall (weighted)": recall_score(y_test, y_pred, average="weighted"),
        "F1-score (weighted)": f1_score(y_test, y_pred, average="weighted"),
        "Log Loss": log_loss(y_test, y_prob, labels=[0, 1, 2]),
    })
    reports[name] = classification_report(y_test, y_pred, target_names=class_names)
    matrices[name] = confusion_matrix(y_test, y_pred)

results = pd.DataFrame(rows).sort_values("F1-score (weighted)", ascending=False)

# 8. Display results
print("MODEL COMPARISON")
print("(Higher is better for accuracy, precision, recall and F1-score; "
      "lower is better for log loss.)")
print("-" * 100)
print(results.round(4).to_string(index=False))
print("-" * 100)
print("Best model by weighted F1-score:", results.iloc[0]["Model"])
print("Best model by log loss         :", results.sort_values("Log Loss").iloc[0]["Model"])

for name in models:
    print(f"\n===== {name} =====")
    print("Classification report:")
    print(reports[name])
    print("Confusion matrix (rows = actual, columns = predicted):")
    print(pd.DataFrame(matrices[name], index=class_names, columns=class_names))
