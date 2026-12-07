from flask import Flask, render_template, request
import joblib
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "models" / "fitness_model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name = request.form["name"]
        steps = int(request.form["steps"])
        sleep = float(request.form["sleep"])
        workout = int(request.form["workout"])

        prediction = model.predict(
            [[steps, sleep, workout]]
        )[0]

        calories = round(steps * 0.04, 2)

        result = {
            "name": name,
            "steps": steps,
            "sleep": sleep,
            "workout": workout,
            "calories": calories,
            "activity": prediction
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(
    host="127.0.0.1",
    port=5000,
    debug=False,
    use_reloader=False
)
