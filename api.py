from flask import Flask, jsonify, request

app = Flask(__name__)

# --- EVENTS DATA ---
events = [
        {"id": 1, "title": "Quizaften", "date": "2026-11-13", "capacity": 3, "participants": ["Anna", "Bo"]},
        {"id": 2, "title": "Brætspilsaften", "date": "2026-08-14", "capacity": 2, "participants": ["Clara"]},
        {"id": 3, "title": "Fredagsbar", "date": "2026-07-15", "capacity": 4, "participants": ["David", "Eva", "Frank"]},
        {"id": 4, "title": "Beer-pong turnering", "date": "2026-06-16", "capacity": 2, "participants": ["Gina", "Hugo"]},
        {"id": 5, "title": "Quizaften", "date": "2026-12-13", "capacity": 4, "participants": ["Anna", "Bo"]}
    ]

# --- FIND EVENTS ---
@app.route('/events', methods=['GET'])
def get_events():
    return jsonify(events)

# --- FIND EVENT VIA ID ---
@app.route('/events/<int:event_id>', methods=['GET'])
def get_event(event_id):
    event = find_event(event_id)
    if event is None:
        return jsonify({"error": "Eventet findes ikke"}), 404
    return jsonify(event)

# --- OPRET EVENT ---
@app.route('/events', methods=['POST'])
def create_event():
    data = request.get_json()

    if not data or not data.get('title') or not data.get('date') or data.get('capacity') is None:
        return jsonify({"error": "Manglende input i felt"}), 400

    capacity = data.get('capacity')
    if not isinstance(capacity, int) or capacity <= 0:
        return jsonify({"error": "Kapacitet skal være et positivt heltal"}), 400

    new_id = max((event['id'] for event in events), default=0) + 1
    new_event = {
        "id": new_id,
        "title": data['title'],
        "date": data['date'],
        "capacity": capacity,
        "participants": []
    }
    events.append(new_event)
    return jsonify(new_event), 201

# --- TILMELD EVENT ---
@app.route('/events/<int:event_id>/signups', methods=['POST'])
def sign_up(event_id):
    data = request.get_json()
    name = data.get('name')
    event = find_event(event_id)

    if event is None:
        return jsonify({"error": "Eventet findes ikke"}), 404

    if not name:
        return jsonify({"error": "Tilmelding uden navn"}), 400

    if name in event['participants']:
        return jsonify({"error": "Personen er allerede tilmeldt"}), 409

    if len(event['participants']) >= event['capacity']:
        return jsonify({"error": "Eventet er fuldt"}), 409

    event['participants'].append(name)

    return jsonify(event), 201

# --- SLET EVENT ---
@app.route('/events/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    event = find_event(event_id)
    if event is None:
        return jsonify({"error": "Eventet findes ikke"}), 404

    events.remove(event)
    return "", 204

# --- SLET TILMELDING ---
@app.route('/events/<int:event_id>/signups/<name>', methods=['DELETE'])
def remove_signup(event_id, name):
    event = find_event(event_id)
    if event is None:
        return jsonify({"error": "Eventet findes ikke"}), 404

    if name not in event['participants']:
        return jsonify({"error": "Tilmelding findes ikke"}), 404

    event['participants'].remove(name)
    return "", 204

# --- FIND EVENT VIA ID HJÆLPEFUNKTION ---
def find_event(event_id):
    for event in events:
        if event['id'] == event_id:
            return event
    return None

# --- KØR APP ---
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)