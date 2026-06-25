from flask import Flask, send_from_directory
from flask_socketio import SocketIO
import eventlet
import random
from datetime import datetime
import threading

eventlet.monkey_patch()

app = Flask(__name__, static_folder='')
socketio = SocketIO(app, cors_allowed_origins='*')

simulation_active = False
simulation_lock = threading.Lock()

def generate_record():
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    if random.random() < 0.12:
        ip = f"10.0.{random.randint(1,254)}.{random.randint(1,254)}"
        packet = random.randint(62000, 65535)
        req = random.randint(780, 1200)
    else:
        ip = f"192.168.1.{random.randint(10,250)}"
        packet = random.randint(40, 1500)
        req = random.randint(1, 18)
    return {
        'Timestamp': timestamp,
        'SourceIP': ip,
        'PacketSize': packet,
        'RequestCount': req
    }


def detection_logic(record):
    return record['PacketSize'] > 60000 and record['RequestCount'] > 500


@socketio.on('connect')
def handle_connect():
    print('Client connected')
    socketio.emit('status', {'message': 'connected'})


@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')


@socketio.on('start_sim')
def handle_start(data=None):
    global simulation_active
    with simulation_lock:
        simulation_active = True
    socketio.start_background_task(simulation_loop)
    socketio.emit('status', {'message': 'simulation_started'})


@socketio.on('stop_sim')
def handle_stop(data=None):
    global simulation_active
    with simulation_lock:
        simulation_active = False
    socketio.emit('status', {'message': 'simulation_stopped'})


def simulation_loop():
    global simulation_active
    print('Simulation loop started')
    while True:
        with simulation_lock:
            if not simulation_active:
                break
        record = generate_record()
        is_anom = detection_logic(record)
        record['anomaly'] = bool(is_anom)
        socketio.emit('record', record)
        eventlet.sleep(2.4)
    print('Simulation loop stopped')


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if path == '' or path == 'index.html':
        return send_from_directory('.', 'index.html')
    return send_from_directory('.', path)


if __name__ == '__main__':
    print('Starting EcoShield real-time server on http://0.0.0.0:5000')
    socketio.run(app, host='0.0.0.0', port=5000)
