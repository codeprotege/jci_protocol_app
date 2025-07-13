from flask import Flask, request, jsonify, render_template
from seating_system.main import arrange_seating
import os

app = Flask(__name__, template_folder='frontend', static_folder='frontend')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/arrange', methods=['POST'])
def arrange():
    attendees = request.json.get('attendees', [])
    seating_arrangement = arrange_seating(attendees)
    return jsonify(seating_arrangement)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
