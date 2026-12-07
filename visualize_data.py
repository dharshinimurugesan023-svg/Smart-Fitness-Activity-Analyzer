import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project path
BASE_DIR = Path(__file__).resolve().parent

# Load dataset
data = pd.read_csv(BASE_DIR / "dataset" / "fitness_data.csv")

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 1. Daily Steps
axes[0, 0].hist(data["steps"], bins=15)
axes[0, 0].set_title("Daily Steps Distribution")
axes[0, 0].set_xlabel("Steps")
axes[0, 0].set_ylabel("Frequency")

# 2. Sleep Hours
axes[0, 1].hist(data["sleep_hours"], bins=15)
axes[0, 1].set_title("Sleep Hours Distribution")
axes[0, 1].set_xlabel("Sleep Hours")

# 3. Workout Minutes
axes[1, 0].hist(data["workout_minutes"], bins=15)
axes[1, 0].set_title("Workout Duration")
axes[1, 0].set_xlabel("Workout Minutes")

# 4. Activity Level
activity_counts = data["activity_level"].value_counts()
axes[1, 1].bar(activity_counts.index, activity_counts.values)
axes[1, 1].set_title("Activity Level Distribution")
axes[1, 1].set_xlabel("Activity Level")
axes[1, 1].set_ylabel("Number of Records")

plt.tight_layout()

# Save chart
output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

plt.savefig(output_dir / "fitness_dashboard.png")

print("Fitness dashboard created successfully!")
print("Saved in output/fitness_dashboard.png")

plt.show()
