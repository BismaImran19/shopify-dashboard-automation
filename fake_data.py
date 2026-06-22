import random
import json
from datetime import datetime, timedelta

random.seed(42)

PRODUCTS = [
    "Classic White T-Shirt", "Denim Jacket", "Running Sneakers",
    "Leather Wallet", "Wireless Earbuds", "Yoga Mat",
    "Coffee Mug", "Backpack", "Sunglasses", "Water Bottle"
]

CITIES = [
    ("Karachi", "Pakistan"), ("Lahore", "Pakistan"), ("New York", "United States"),
    ("London", "United Kingdom"), ("Dubai", "United Arab Emirates"),
    ("Toronto", "Canada"), ("Sydney", "Australia")
]

STATUSES = ["paid", "paid", "paid", "paid", "refunded", "pending"]


def generate_fake_orders(num_orders=500):
    orders = []
    start_date = datetime.now() - timedelta(days=90)

    for i in range(1, num_orders + 1):
        order_date = start_date + timedelta(days=random.randint(0, 90))
        city, country = random.choice(CITIES)
        num_items = random.randint(1, 3)

        line_items = []
        for _ in range(num_items):
            product = random.choice(PRODUCTS)
            price = round(random.uniform(10, 150), 2)
            qty = random.randint(1, 3)
            line_items.append({
                "title": product,
                "price": price,
                "quantity": qty
            })

        orders.append({
            "id": 1000 + i,
            "order_number": 1000 + i,
            "created_at": order_date.strftime("%Y-%m-%d"),
            "email": f"customer{i}@example.com",
            "financial_status": random.choice(STATUSES),
            "shipping_address": {"city": city, "country": country},
            "line_items": line_items,
            "refunds": [{"total_price": str(round(random.uniform(10, 50), 2))}]
                       if random.random() < 0.1 else []
        })

    return orders


def generate_fake_customers(num_customers=100):
    customers = []
    for i in range(1, num_customers + 1):
        city, country = random.choice(CITIES)
        customers.append({
            "id": 2000 + i,
            "email": f"customer{i}@example.com",
            "total_spent": str(round(random.uniform(20, 2000), 2)),
            "orders_count": random.randint(1, 15),
            "created_at": (datetime.now() - timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d"),
            "default_address": {"city": city, "country": country}
        })
    return customers


if __name__ == "__main__":
    orders = generate_fake_orders(500)
    customers = generate_fake_customers(100)

    with open("fake_orders.json", "w") as f:
        json.dump({"orders": orders}, f, indent=2)

    with open("fake_customers.json", "w") as f:
        json.dump({"customers": customers}, f, indent=2)

    print(f"Generated {len(orders)} fake orders → fake_orders.json")
    print(f"Generated {len(customers)} fake customers → fake_customers.json")