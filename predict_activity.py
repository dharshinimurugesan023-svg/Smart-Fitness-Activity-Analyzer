import joblib
from pathlib import Path

# Load trained model
BASE_DIR = Path(__file__).resolve().parent
model_path = BASE_DIR / "models" / "fitness_model.pkl"

model = joblib.load(model_path)

print("================================")
print(" SMART FITNESS ACTIVITY ANALYZER")
print("================================")

# Get user details
name = input("Enter your name: ")
steps = int(input("Enter daily steps: "))
sleep = float(input("Enter sleep hours: "))
workout = int(input("Enter workout minutes: "))

# Predict activity
user_data = [[steps, sleep, workout]]

prediction = model.predict(user_data)[0]

# Calculate estimated calories
calories = round(steps * 0.04, 2)

# Display report
print("\n========== FITNESS REPORT ==========")
print("Name:", name)
print("Daily Steps:", steps)
print("Sleep Hours:", sleep)
print("Workout Minutes:", workout)
print("Estimated Calories:", calories)
print("Predicted Activity Level:", prediction)
print("====================================")
print("Prediction completed successfully!")
