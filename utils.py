import json
from datetime import datetime

def save_history(amount, from_curr, to_curr, result, file_path="history.json"):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "from": from_curr,
        "to": to_curr,
        "amount": amount,
        "result": result
    }
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            history = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append(entry)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)