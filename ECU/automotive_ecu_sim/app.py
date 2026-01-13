from flask import Flask, render_template, jsonify
import datetime
import os

app = Flask(__name__)

# ECU States
ignition = "OFF"
engine = "OFF"
speed = 0
rpm = 0

# Log file
LOG_FILE = "ecu_log.csv"
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w") as file:
        file.write("timestamp,ignition,engine,speed,rpm\n")

def log_data():
    with open(LOG_FILE, "a") as file:
        file.write(
            f"{datetime.datetime.now()},{ignition},{engine},{speed},{rpm}\n"
        )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ignition/on')
def ignition_on():
    global ignition
    ignition = "ON"
    return status()

@app.route('/ignition/off')
def ignition_off():
    global ignition, engine, speed, rpm
    ignition = "OFF"
    engine = "OFF"
    speed = 0
    rpm = 0
    return status()

@app.route('/engine/on')
def engine_on():
    global engine, speed, rpm
    if ignition == "ON":
        engine = "ON"
        speed = 20
        rpm = 1500
    return status()

@app.route('/engine/off')
def engine_off():
    global engine, speed, rpm
    engine = "OFF"
    speed = 0
    rpm = 0
    return status()

@app.route('/speed/<int:value>')
def set_speed(value):
    global speed, rpm
    if ignition == "ON" and engine == "ON":
        speed = value
        rpm = 800 + (speed * 40)
    else:
        speed = 0
        rpm = 0
    return status()

def status():
    log_data()
    return jsonify({
        "ignition": ignition,
        "engine": engine,
        "speed": speed,
        "rpm": rpm
    })

if __name__ == '__main__':
    app.run(debug=True)
