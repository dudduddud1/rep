import time
import requests
import json
import os

URL = "https://stripchat.com/api/front/v2/models/246209975/chat"
SEARCH_KEY = "spanking"
FILE = "values.json"

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

saved_values = load_data()

while True:
    try:
        
        response = requests.get(URL, timeout=10)
        data = response.json()

        
        if SEARCH_KEY in data:
            value = data[SEARCH_KEY]

            
            if value not in saved_values:
                saved_values.append(value)
                save_data(saved_values)
                print("Saved:", value)

    except Exception as e:
        print("Error:", e)

    time.sleep(2)
