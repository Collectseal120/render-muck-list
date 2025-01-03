from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'c0mh3470ct1h37tmc432tc31tv349v8j'
socketio = SocketIO(app, async_mode='eventlet')

# List to store usernames
usernames = []
checkbox_states = {}
@app.route('/')
def home():
    return render_template('index.html')

@socketio.on('checkbox_change')
def handle_checkbox_change(data):
    checkbox_states[data['value']] = data['checked']
    emit('update_checkboxes', data, broadcast=True)

@socketio.on('connect')
def handle_connect():
    # Send the current checkbox states to the new client
    emit('load_checkboxes', checkbox_states)

if __name__ == '__main__':
    socketio.run(app, host="0.0.0.0", port=os.environ.get("PORT", 5000))
