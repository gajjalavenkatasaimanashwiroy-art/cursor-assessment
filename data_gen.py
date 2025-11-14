import os
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from faker import Faker


def random_date_within(days_back: int = 730) -> datetime:
    """Return a random datetime within the past `days_back` days."""
    end = datetime.now()
    start = end - timedelta(days=days_back)
    random_offset = random.random() * (end - start)
    return start + random_offset


def main() -> None:
    random.seed(42)
    fake = Faker()
    Faker.seed(42)

    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    num_customers = random.randint(150, 250)
    num_products = random.randint(120, 180)
    num_orders = random.randint(180, 260)
    num_reviews = random.randint(160, 220)

    # Customers
    customers = []
    for cid in range(1, num_customers + 1):
        customers.append(
            {
                "customer_id": cid,
                "name": fake.name(),
                "email": fake.unique.email(),
                "signup_date": random_date_within().date().isoformat(),
                "country": fake.country(),
            }
        )
    fake.unique.clear()

    # Products
    product_categories = [
        "Electronics",
        "Home & Kitchen",
        "Books",
        "Clothing",
        "Health",
        "Sports",
        "Beauty",
        "Toys",
    ]

    products = []
    for pid in range(1, num_products + 1):
        category = random.choice(product_categories)
        products.append(
            {
                "product_id": pid,
                "name": fake.unique.catch_phrase(),
                "category": category,
                "price": round(random.uniform(5, 500), 2),
            }
        )
    fake.unique.clear()

    # Orders
    order_statuses = ["pending", "processing", "shipped", "delivered", "returned"]
    orders = []
    for oid in range(1, num_orders + 1):
        customer = random.choice(customers)
        orders.append(
            {
                "order_id": oid,
                "customer_id": customer["customer_id"],
                "order_date": random_date_within().date().isoformat(),
                "total_amount": 0.0,  # placeholder, will update after items
                "status": random.choice(order_statuses),
            }
        )

    # Order Items
    order_items = []
    order_totals = {order["order_id"]: 0.0 for order in orders}
    order_item_id = 1

    for order in orders:
        num_items = random.randint(1, 5)
        for _ in range(num_items):
            product = random.choice(products)
            quantity = random.randint(1, 4)
            unit_price = product["price"]
            line_total = quantity * unit_price

            order_items.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": order["order_id"],
                    "product_id": product["product_id"],
                    "quantity": quantity,
                    "unit_price": unit_price,
                }
            )
            order_totals[order["order_id"]] += line_total
            order_item_id += 1

    for order in orders:
        order["total_amount"] = round(order_totals[order["order_id"]], 2)

    # Reviews
    reviews = []
    for rid in range(1, num_reviews + 1):
        customer = random.choice(customers)
        product = random.choice(products)
        reviews.append(
            {
                "review_id": rid,
                "product_id": product["product_id"],
                "customer_id": customer["customer_id"],
                "rating": random.randint(1, 5),
                "review_text": fake.sentence(nb_words=12),
                "review_date": random_date_within().date().isoformat(),
            }
        )

    # Save CSV files
    pd.DataFrame(customers).to_csv(data_dir / "customers.csv", index=False)
    pd.DataFrame(products).to_csv(data_dir / "products.csv", index=False)
    pd.DataFrame(orders).to_csv(data_dir / "orders.csv", index=False)
    pd.DataFrame(order_items).to_csv(data_dir / "order_items.csv", index=False)
    pd.DataFrame(reviews).to_csv(data_dir / "reviews.csv", index=False)

    print("CSV files created")


if __name__ == "__main__":
    main()


