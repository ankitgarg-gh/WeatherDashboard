from flask import Flask, render_template, request
import requests

app = Flask(__name__)
API_KEY = "your_api_key_here"
API_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = request.form.get("city")
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(API_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        return render_template("weather.html", weather=data)
    else:
        return "City not found.", 404

if __name__ == "__main__":
    app.run(debug=True)
