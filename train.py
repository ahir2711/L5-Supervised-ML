# M6 - Complete Classification Pipeline on Open Dataset
# Dataset: Breast Cancer Wisconsin (Open - sklearn)
# Business Objective: Predict malignant vs benign to assist early diagnosis

import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import joblib

# 1. Load Open Dataset
data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

TARGET = 'target'
FEATURES = [c for c in df.columns if c != TARGET]
X, y = df[FEATURES], df[TARGET]

# 2. Split - Stratified, Test Locked
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Pipeline: Impute + Scale + Model
pipe = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler()),
    ('model', RandomForestClassifier(random_state=42))
])

# 4. Tuning - Training Only
param_grid = {
    'model__n_estimators': [100, 200],
    'model__max_depth': [5, 10, None],
    'model__min_samples_split': [2, 5]
}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
grid = GridSearchCV(pipe, param_grid, cv=cv, scoring='f1')
grid.fit(X_train, y_train)

print("Best Params:", grid.best_params_)
print(f"Best CV F1: {grid.best_score_:.4f}")

# 5. Final Evaluation - Test Only Once
best = grid.best_estimator_
y_pred = best.predict(X_test)

metrics = {
    'Accuracy': accuracy_score(y_test, y_pred),
    'Precision': precision_score(y_test, y_pred),
    'Recall': recall_score(y_test, y_pred),
    'F1': f1_score(y_test, y_pred),
    'Confusion Matrix': confusion_matrix(y_test, y_pred).tolist()
}
print(metrics)
print(classification_report(y_test, y_pred))

# 6. Save Model
import os
os.makedirs('reports', exist_ok=True)  # Aa line j add karvani chhe

joblib.dump(best, 'model.pkl')
pd.DataFrame([metrics]).to_csv('reports/metrics.csv', index=False)
print("Saved: model.pkl and reports/metrics.csv")