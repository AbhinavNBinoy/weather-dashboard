import os
from dotenv import load_dotenv

load_dotenv()

from flask import Flask, request, render_template, redirect, url_for, flash
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-only-change-me")


@app.route("/")
def home():
    cities = ["Kochi", "Chennai", "Mumbai", "Delhi", "Bengaluru",'Kolkata']
    return render_template("index.html", cities=cities)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {name}!"

@app.route("/add/<int:a>/<int:b>")
def add(a,b):
    c=a+b
    return str(c)


@app.route("/search", methods=["POST"])
def search():
    city = request.form.get("city", "").strip()
    if not city:
        flash("Please enter a city name.", "error")
        return redirect(url_for("home"))
    return redirect(url_for("weather", city=city))


@app.route("/weather/<city>")
def weather(city):
    data = {
        "city": city.title(),
        "country": "India",
        "temp": 31,
        "condition": "Partly cloudy",
        "humidity": 74,
        "wind": 12,
        "feels_like": 35,
        "forecast": [
            {"day": "Sat", "temp": 32, "condition": "Sunny"},
            {"day": "Sun", "temp": 29, "condition": "Rain"},
            {"day": "Mon", "temp": 28, "condition": "Rain"},
            {"day": "Tue", "temp": 30, "condition": "Cloudy"},
            {"day": "Wed", "temp": 32, "condition": "Sunny"},
        ],
    }
    return render_template("weather.html", weather=data)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)