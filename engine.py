import pandas as pd
from rules import apply_rules

def load_data(path):
    return pd.read_csv(path)

def detect_fraud(df):
    results = []

    for _, row in df.iterrows():
        flags = apply_rules(row)

        if flags:
            results.append({
                "transaction_id": int(row['transaction_id']),
                "flags": flags
            })

    return results
