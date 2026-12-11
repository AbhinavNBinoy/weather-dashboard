from flask import Flask, request, render_template

app = Flask(__name__)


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


@app.route("/search")
def search():
    city = request.args.get("city", "nobody")
    return f"You searched for {city}"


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
    return "Oops! That page doesn't exist.", 404


if __name__ == "__main__":
    app.run(debug=True)