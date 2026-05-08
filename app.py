from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route("/")
def home():
    data = {
        "speed": random.randint(15, 35),
        "distance": round(random.uniform(2, 15), 2),
        "battery": random.randint(40, 100),
        "max_speed": random.randint(30, 45),
        "ride_time": random.randint(10, 90)
    }

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)