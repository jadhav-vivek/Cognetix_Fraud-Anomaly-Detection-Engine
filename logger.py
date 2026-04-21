import os
from datetime import datetime

def log_alerts(results):
    os.makedirs("logs", exist_ok=True)

    with open("logs/fraud_log.txt", "a") as f:
        f.write(f"\n--- {datetime.now()} ---\n")
        for r in results:
            f.write(f"Transaction {r['transaction_id']} flagged: {', '.join(r['flags'])}\n")
