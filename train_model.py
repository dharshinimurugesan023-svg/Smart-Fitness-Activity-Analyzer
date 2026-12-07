import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Load dataset
data = pd.read_csv(BASE_DIR / "dataset" / "fitness_data.csv")

# Input features and target
X = data[["steps", "sleep_hours", "workout_minutes"]]
y = data["activity_level"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("================================")
print(" FITNESS ML MODEL TRAINING")
print("================================")

print("Total Dataset Records:", len(data))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save trained model
model_path = BASE_DIR / "models" / "fitness_model.pkl"
joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Location:", model_path)
