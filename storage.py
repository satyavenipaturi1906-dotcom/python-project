import json
import os

DATA_FILE = "hospital_data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"patients": {}, "doctors": {}, "appointments": {}}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: data file is corrupted or unavailable. Starting with empty data.")
        return {"patients": {}, "doctors": {}, "appointments": {}}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
