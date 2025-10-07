from modules.engine import simulate_event

def test_login_fail():
    event = {"type": "login", "source": "external", "success": False}
    rules = [
        {"conditions": {"type": "login", "source": "external", "success": False}, "action": "Generar alerta"}
    ]
    assert simulate_event(event, rules) == "Generar alerta"

def test_no_match():
    event = {"type": "login", "source": "internal", "success": True}
    rules = []
    assert simulate_event(event, rules) == "No acción"