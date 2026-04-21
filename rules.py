def apply_rules(txn):
    flags = []

    if txn['amount'] > 50000:
        flags.append("High Amount")

    if txn['status'] == "failed":
        flags.append("Failed Transaction")

    if txn['location'] not in ["India"]:
        flags.append("Foreign Transaction")

    return flags
