# L5 - Supervised ML: Problem Brief + Baseline Code
# Business Objective: Predict customer churn so retention team can intervene
# ML Type: Supervised - Classification

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, classification_report

# 1. LOAD DATA
# Replace this with your own csv
# df = pd.read_csv("your_data.csv")
# For demo, using sklearn built-in dataset
from sklearn.datasets import load_breast_cancer
data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

# 2. DEFINE TARGET & FEATURES
TARGET = 'target'  # What we want to predict: 0 / 1
FEATURES = [c for c in df.columns if c != TARGET]  # Inputs model can use

X = df[FEATURES]
y = df[TARGET]

print(f"Target: {TARGET}")
print(f"Features ({len(FEATURES)}): {FEATURES[:5]} ...")
print(f"Business Objective: Predict target to take action before it happens")

# 3. TRAIN / TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. BASELINE MODEL - Must beat this
# Baseline = Predict majority class for everyone
baseline = DummyClassifier(strategy='most_frequent')
baseline.fit(X_train, y_train)
y_pred_base = baseline.predict(X_test)

print("\n--- BASELINE (Dummy - Majority Class) ---")
print(f"Accuracy: {accuracy_score(y_test, y_pred_base):.4f}")
print(f"Recall: {recall_score(y_test, y_pred_base):.4f}")

# 5. SIMPLE SUPERVISED MODEL - Logistic Regression
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("\n--- SUPERVISED MODEL (Logistic Regression) ---")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print(f"Recall: {recall_score(y_test, y_pred):.4f}")
print("\n", classification_report(y_test, y_pred))

# 6. DECISION: Did we beat baseline?
if accuracy_score(y_test, y_pred) > accuracy_score(y_test, y_pred_base):
    print("\n✅ Model BEATS baseline -> Useful")
else:
    print("\n❌ Model DOES NOT beat baseline -> Not useful")