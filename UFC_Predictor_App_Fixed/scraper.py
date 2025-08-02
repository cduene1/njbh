import json
import os

def get_fight_data(from_backup=False):
    filepath = os.path.join(os.path.dirname(__file__), "backup_event.json")
    if from_backup:
        with open(filepath, "r") as f:
            return json.load(f)
    try:
        # Simulate fetching real data (placeholder)
        raise Exception("Blocked by site")  # Comment this out for real use
    except:
        with open(filepath, "r") as f:
            return json.load(f)