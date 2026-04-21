from engine import load_data, detect_fraud
from logger import log_alerts

def run():
    df = load_data("data/transactions.csv")

    results = detect_fraud(df)

    print("\nFlagged Transactions:")
    for r in results:
        print(f"Transaction {r['transaction_id']} → {r['flags']}")

    log_alerts(results)
    print("\nAlerts logged in 'logs/' folder")

if __name__ == "__main__":
    run()
