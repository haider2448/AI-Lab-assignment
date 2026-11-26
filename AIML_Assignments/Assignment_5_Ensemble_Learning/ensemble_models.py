"""
Practical Assignment 5: Ensemble Learning
Stacking, AdaBoost and Voting ensembles compared with base classifiers
on the Wine dataset.

Name: Haider Shikalgar
"""
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import StackingClassifier, AdaBoostClassifier, VotingClassifier

data = load_wine()
X, y = data.data, data.target

scaler = StandardScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Base classifiers
svm = SVC(probability=True)
dt = DecisionTreeClassifier()
knn = KNeighborsClassifier()
nb = GaussianNB()

# Ensemble models
stack_model = StackingClassifier(
    estimators=[('svm', svm), ('dt', dt), ('knn', knn)],
    final_estimator=GaussianNB()
)

ada_model = AdaBoostClassifier(estimator=DecisionTreeClassifier(), n_estimators=50)

vote_model = VotingClassifier(
    estimators=[('svm', svm), ('dt', dt), ('knn', knn)],
    voting='hard'
)

models = {
    "SVM": svm,
    "DecisionTree": dt,
    "KNN": knn,
    "NaiveBayes": nb,
    "Stacking": stack_model,
    "AdaBoost": ada_model,
    "Voting": vote_model
}

results = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)
    prec = precision_score(y_test, pred, average='weighted')
    rec = recall_score(y_test, pred, average='weighted')
    f1 = f1_score(y_test, pred, average='weighted')

    results[name] = [acc, prec, rec, f1]

print("Model [Accuracy, Precision, Recall, F1-score]")
for m, r in results.items():
    print(m, r)
