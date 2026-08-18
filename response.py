from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
BLOCK_FILE = BASE_DIR / "logs" / "blocked_ips.txt"


def block_ip(ip):
    BLOCK_FILE.parent.mkdir(parents=True, exist_ok=True)

    with BLOCK_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now().isoformat()} | {ip}\n")

    print(
        f"[RESPONSE] Simulated block-list update for source IP: {ip}"
    )


def evaluate_response(alert):
    severity = int(alert.get("severity", 3))
    ip = alert.get("source_ip", "Unknown")

    if severity == 1:
        block_ip(ip)
    elif severity == 2:
        print(f"[RESPONSE] Medium-severity event from {ip}")
    else:
        print(f"[RESPONSE] Monitoring low-severity event from {ip}")
