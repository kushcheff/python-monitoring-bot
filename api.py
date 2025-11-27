from flask import Flask, jsonify
from fake_sensor import get_temperature
from system_monitor import get_system_info

app = Flask(__name__)

@app.get("/temp")
def temp():
    return jsonify({"temperature": get_temperature()})

@app.get("/system")
def system():
    return jsonify(get_system_info())

if __name__ == "__main__":
    app.run(port=5000, debug=True)

