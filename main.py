from modules.engine import load_rules, simulate_event

def main():
    rules = load_rules("rules.json")
    events = [
        {"id": "evt001", "type": "login", "source": "external", "success": False},
        {"id": "evt002", "type": "file_access", "source": "internal", "filename": "secret.docx"}
    ]

    for event in events:
        result = simulate_event(event, rules)
        print(f"Evento {event['id']} → Acción: {result}")

if __name__ == "__main__":
    main()