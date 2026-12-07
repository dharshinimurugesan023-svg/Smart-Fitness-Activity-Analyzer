print("===================================")
print("   SMART FITNESS ACTIVITY ANALYZER")
print("===================================")

# User Details
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Fitness Details
steps = int(input("Enter daily steps: "))
sleep = float(input("Enter sleep hours: "))
workout = int(input("Enter workout minutes: "))

# Calories Estimation
calories = steps * 0.04

# Activity Classification
if steps < 3000:
    activity = "Low Activity"
elif steps < 7000:
    activity = "Moderate Activity"
else:
    activity = "High Activity"

# Sleep Analysis
if sleep < 6:
    sleep_status = "Insufficient Sleep"
elif sleep < 8:
    sleep_status = "Moderate Sleep"
else:
    sleep_status = "Good Sleep"

# Workout Analysis
if workout < 20:
    workout_status = "Try to be more active"
else:
    workout_status = "Good workout routine"

# Fitness Report
print("\n===================================")
print("          FITNESS REPORT")
print("===================================")

print("Name:", name)
print("Age:", age)
print("Daily Steps:", steps)
print("Sleep Hours:", sleep)
print("Workout Minutes:", workout)
print("Estimated Calories:", round(calories, 2))
print("Activity Level:", activity)
print("Sleep Status:", sleep_status)
print("Workout Status:", workout_status)

print("===================================")
print("       THANK YOU!")
print("===================================")
