from flask import Flask, render_template, jsonify
import serial
import threading
import time

app = Flask(__name__)

# Replace with your correct COM port
arduino = serial.Serial('COM8', 9600, timeout=1)
sensor_value = 0

# Read Arduino data continuously
def read_from_arduino():
    global sensor_value
    while True:
        try:
            line = arduino.readline().decode('utf-8').strip()
            if line.isdigit():
                sensor_value = int(line)
                print(f"Gas Sensor Value: {sensor_value}")
        except Exception as e:
            print("Error reading from Arduino:", e)
        time.sleep(0.1)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def data():
    global sensor_value
    return jsonify({'value': sensor_value})

if __name__ == '__main__':
    thread = threading.Thread(target=read_from_arduino)
    thread.daemon = True
    thread.start()
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5000)
