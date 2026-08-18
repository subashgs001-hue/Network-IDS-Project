import json
import time
from pathlib import Path

from database import save_alert, initialize_database
from response import evaluate_response

BASE_DIR = Path(__file__).resolve().parent
EVE_FILE = BASE_DIR / "logs" / "eve.json"


def process_event(event):
    if event.get("event_type") != "alert":
        return

    alert_info = event.get("alert") or {}

    alert = {
        "timestamp": event.get("timestamp", ""),
        "source_ip": event.get("src_ip", "Unknown"),
        "source_port": event.get("src_port", 0),
        "destination_ip": event.get("dest_ip", "Unknown"),
        "destination_port": event.get("dest_port", 0),
        "protocol": event.get("proto", "Unknown"),
        "signature": alert_info.get("signature", "Unknown"),
        "category": alert_info.get("category", "Unknown"),
        "severity": alert_info.get("severity", 3),
        "action": alert_info.get("action", "alert"),
    }

    save_alert(alert)
    evaluate_response(alert)

    print("\n========== INTRUSION DETECTED ==========")
    print("Time       :", alert["timestamp"])
    print("Source     :", f'{alert["source_ip"]}:{alert["source_port"]}')
    print(
        "Destination:",
        f'{alert["destination_ip"]}:{alert["destination_port"]}',
    )
    print("Protocol   :", alert["protocol"])
    print("Category   :", alert["category"])
    print("Signature  :", alert["signature"])
    print("Severity   :", alert["severity"])
    print("Action     :", alert["action"])
    print("========================================")


def monitor():
    initialize_database()
    print("Network IDS monitor started.")
    print(f"Watching: {EVE_FILE}")

    while True:
        if not EVE_FILE.exists():
            print("Waiting for logs/eve.json ...")
            time.sleep(2)
            continue

        with EVE_FILE.open("r", encoding="utf-8", errors="ignore") as file:
            file.seek(0, 2)

            while True:
                line = file.readline()

                if not line:
                    time.sleep(0.5)
                    continue

                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue

                process_event(event)


if __name__ == "__main__":
    monitor()
