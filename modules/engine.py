import json

def load_rules(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)

def simulate_event(event, rules):
    for rule in rules:
        conditions = rule["conditions"]
        if all(event.get(k) == v for k, v in conditions.items()):
            return rule["action"]
    return "No acción"