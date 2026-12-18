# Weather dashboard

A small Flask web app where you search for a city and see its current
weather and a 5-day forecast. Built as my first Flask project.

![Screenshot of the weather dashboard](docs/screenshot.png)

## Features

- City search with input validation and friendly error messages
- Current temperature, humidity, wind and feels-like values
- 5-day forecast
- Celsius/Fahrenheit toggle
- JSON endpoint at `/api/weather/<city>`
- Responsive layout that works on phones

## Tech stack

Python, Flask, Jinja2, HTML/CSS, JavaScript, the
[Open-Meteo](https://open-meteo.com/) API (no API key needed)

## Setup

1. Clone the repo:

   ```
   git clone https://github.com/AbhinavNBinoy/weather-dashboard.git
   cd weather-dashboard
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # macOS/Linux
   ```

3. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

4. Create your `.env` file from the example and set a secret key:

   ```
   copy .env.example .env         # Windows
   cp .env.example .env           # macOS/Linux
   ```

   Generate a key with:

   ```
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

   and paste it as the value of `SECRET_KEY` in `.env`.

5. Run the app:

   ```
   python app.py
   ```

   Then open http://127.0.0.1:5000

## Project structure

- `app.py` - routes and app setup
- `weather_service.py` - all API calls and data formatting
- `templates/` - Jinja2 HTML templates
- `static/` - CSS and JavaScript

## What I learned

Routing, Jinja2 templates and inheritance, forms (GET/POST and
Post/Redirect/Get), calling external APIs with error handling, keeping
secrets out of Git, and a branch, pull request and merge workflow.

## Credits

Weather data from [Open-Meteo](https://open-meteo.com/).