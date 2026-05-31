import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file)


def set_goal(user_id, goal):
    data = load_data()
    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = {"water": 0, "goal": goal}
    else:
        data[user_id]["goal"] = goal

    save_data(data)


def add_water(user_id, amount):
    data = load_data()
    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = {"water": 0, "goal": 2000}

    data[user_id]["water"] += amount

    save_data(data)

    return data[user_id]


def get_stats(user_id):
    data = load_data()
    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = {"water": 0, "goal": 2000}

    return data[user_id]