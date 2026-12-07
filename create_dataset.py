import pandas as pd
import random
import os

random.seed(42)

data = []

for i in range(500):
    steps = random.randint(500, 15000)
    sleep = round(random.uniform(4, 10), 1)
    workout = random.randint(0, 120)

    calories = round(steps * 0.04, 2)

    if steps < 3000:
        activity = "Low"
    elif steps < 7000:
        activity = "Moderate"
    else:
        activity = "High"

    data.append({
        "steps": steps,
        "sleep_hours": sleep,
        "workout_minutes": workout,
        "calories": calories,
        "activity_level": activity
    })

df = pd.DataFrame(data)

os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/fitness_data.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("\nTotal Records:", len(df))
print("\nDataset saved in dataset folder.")
