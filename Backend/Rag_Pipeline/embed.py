import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def load_data():
    orders_path = os.path.join(BASE_DIR, "data", "orders.json")
    policies_path = os.path.join(BASE_DIR, "data", "policies.json")

    with open(orders_path) as f:
        orders = json.load(f)

    with open(policies_path) as f:
        policies = json.load(f)

    docs = []

    for o in orders:
        docs.append(
            f"Order ID: {o.get('order_id')}, Item: {o.get('item')}, Status: {o.get('status')}"
        )

    docs.append(f"Return Policy: {policies['returns']}")
    docs.append(f"Refund Policy: {policies['refunds']}")

    return docs