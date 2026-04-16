import os
import subprocess
import threading
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run_script(script_dir, script_name):
    # Runs the game in a separate thread so it doesn't block the request
    target_dir = os.path.join(BASE_DIR, script_dir)
    subprocess.Popen(['python', script_name], cwd=target_dir)

@app.route('/launch/chess')
def launch_chess():
    try:
        run_script(os.path.join("chess-game-using-pygame-in-python", "Chess Game Using Pygame in Python"), "chess.py")
        return jsonify({"status": "success"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/launch/carrom')
def launch_carrom():
    try:
        run_script("carrom", "start_menu.py")
        return jsonify({"status": "success"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    print("Game Launcher Server running on port 5505...")
    app.run(port=5505)
