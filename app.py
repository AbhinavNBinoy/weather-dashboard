"""Weather dashboard: a small Flask app that shows current weather and a forecast."""
import os
from dotenv import load_dotenv
from weather_service import get_coordinates, get_weather, WeatherError
from flask import Flask, request, render_template, redirect, url_for, flash, jsonify

load_dotenv()

from flask import Flask, request, render_template, redirect, url_for, flash
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not set. Copy .env.example to .env and fill it in.")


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
    try:
        location = get_coordinates(city)
        if location is None:
            flash(f"Couldn't find a city called '{city}'. Check the spelling and try again.", "error")
            return redirect(url_for("home"))
        data = get_weather(location)
    except WeatherError as exc:
        flash(str(exc), "error")
        return redirect(url_for("home"))

    return render_template("weather.html", weather=data)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
@app.route("/api/weather/<city>")
def api_weather(city):
    try:
        location = get_coordinates(city)
        if location is None:
            return jsonify({"error": f"City '{city}' not found"}), 404
        data = get_weather(location)
    except WeatherError as exc:
        return jsonify({"error": str(exc)}), 502
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)