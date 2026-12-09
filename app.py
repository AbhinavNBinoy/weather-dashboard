from flask import Flask,request

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello, Abhinav!"


@app.route("/about")
def about():
    return "This is my weather dashboard."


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


if __name__ == "__main__":
    app.run(debug=True)