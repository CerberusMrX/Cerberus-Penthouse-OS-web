from flask import Flask, request, jsonify, render_template
import sys
import os
import json

# Add project root to path
sys.path.append("/home/cerberusmrxi/Desktop/Cerberus Penthouse")

from core.cerebrum.main import CerebrumCore

app = Flask(__name__, template_folder="../desktop/shell", static_folder="../desktop/shell", static_url_path='')
cerebrum = CerebrumCore()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/command', methods=['POST'])
def command():
    data = request.json
    cmd = data.get('command')
    if not cmd:
        return jsonify({"status": "ERROR", "message": "No command provided"}), 400
    
    result = cerebrum.execute_nl_command(cmd)
    return jsonify(result)

@app.route('/api/status', methods=['GET'])
def status():
    # Mock system status telemetry
    return jsonify({
        "status": "OPTIMIZED",
        "cpu_load": 12,
        "memory_usage": 34,
        "active_threads": 8,
        "security_level": "MAXIMUM"
    })

@app.route('/api/workspace', methods=['GET', 'POST'])
def workspace():
    if request.method == 'GET':
        return jsonify({
            "workspaces": ["Default", "Research", "Development", "Security"],
            "current": "Default"
        })
    else:
        name = request.json.get('name')
        return jsonify({"status": "SUCCESS", "message": f"Workspace switched to {name}"})

@app.route('/api/settings', methods=['POST'])
def settings():
    data = request.json
    # In a real OS, we'd persist this to a DB or config file
    return jsonify({"status": "SUCCESS", "message": "Global settings synchronized."})

if __name__ == "__main__":
    # Ensure dependencies are installed
    # In a real shell, we'd use 'pip install flask flask-cors'
    app.run(host='0.0.0.0', port=5001)
