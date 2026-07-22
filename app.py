from flask import Flask, render_template

app = Flask(__name__)

weather_data = [
    {
        "day": "Monday",
        "date": "Jun 1",
        "periods": [
            {"label": "Morning", "icon": "☀️", "temp": "18°C", "desc": "Clear"},
            {"label": "Afternoon", "icon": "🌤️", "temp": "24°C", "desc": "Warm"},
            {"label": "Night", "icon": "🌙", "temp": "15°C", "desc": "Calm"},
        ],
    },
    {
        "day": "Tuesday",
        "date": "Jun 2",
        "periods": [
            {"label": "Morning", "icon": "🌥️", "temp": "17°C", "desc": "Mild"},
            {"label": "Afternoon", "icon": "⛅", "temp": "22°C", "desc": "Partly cloudy"},
            {"label": "Night", "icon": "🌌", "temp": "14°C", "desc": "Clear"},
        ],
    },
    {
        "day": "Wednesday",
        "date": "Jun 3",
        "periods": [
            {"label": "Morning", "icon": "🌧️", "temp": "16°C", "desc": "Light rain"},
            {"label": "Afternoon", "icon": "⛈️", "temp": "20°C", "desc": "Showers"},
            {"label": "Night", "icon": "🌙", "temp": "13°C", "desc": "Cool"},
        ],
    },
    {
        "day": "Thursday",
        "date": "Jun 4",
        "periods": [
            {"label": "Morning", "icon": "🌤️", "temp": "19°C", "desc": "Sunny"},
            {"label": "Afternoon", "icon": "☀️", "temp": "25°C", "desc": "Hot"},
            {"label": "Night", "icon": "🌙", "temp": "16°C", "desc": "Clear"},
        ],
    },
    {
        "day": "Friday",
        "date": "Jun 5",
        "periods": [
            {"label": "Morning", "icon": "🌦️", "temp": "18°C", "desc": "Drizzle"},
            {"label": "Afternoon", "icon": "🌥️", "temp": "21°C", "desc": "Cloudy"},
            {"label": "Night", "icon": "🌙", "temp": "14°C", "desc": "Quiet"},
        ],
    },
]

@app.route('/')
def index():
    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)
