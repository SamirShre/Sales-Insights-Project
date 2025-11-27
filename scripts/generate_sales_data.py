import random
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path

NUM_ROWS = 1000

DATA_DIR = Path(__file__).resolve().parents[1]/ "data"
DATA_DIR.mkdir(exist_ok=True)

OUTPUT_PATH = DATA_DIR / "sales_data.csv"

regions = ["North", "South", "East", "West"]
payment_methods = ["Credit Card", "Debit Card", "Cash", "Online"]
products = [{"category": "Electronis", "name": "Mouse", "price": 24.99},
            {"category": "Electronis", "name": "Keyboard", "price": 49.99},
            {"category": "Furniture", "name": "Chair", "price": 89.99},
            {"category": "Furniture", "name": "Desk", "price": 199.99},
            {"category": "Clothing", "name": "T-Shirt", "price": 14.99},
            {"category": "Clothing", "name": "Jeans", "price": 39.99},
            {"category": "Toys", "name": "Action Figure", "price": 12.99},
            {"category": "Toys", "name": "Board Game", "price": 29.99},
            {"category": "Books", "name": "Novel", "price": 9.99},
            {"category": "Books", "name": "Biography", "price": 19.99},
            {"category": "Home Goods", "name": "Lamp", "price": 29.99},
            {"category": "Home Goods", "name": "Curtains", "price":69.99}
            ]

def random_date_in_the_last_n_days (n_days: int= 365) -> datetime:
    today= datetime.today()
    offset_days= random.randint(0, n_days)
    return today - timedelta(days= offset_days)

def generate_sales_data(num_rows: int= NUM_ROWS):
    rows = []

    for i in range(1, num_rows + 1):
        order_id = i
        customer_id = random.randint(1, 357)
        order_date = random_date_in_the_last_n_days(365)
        region = random.choice(regions)
        payment_method = random.choice(payment_methods)
        product = random.choice(products)
        quantity = random.randint(1, 10)
        unit_price = product["price"]
        total_price = unit_price * quantity

        row= {
            "order_id": order_id,
            "customer_id": customer_id,
            "order_date": order_date.strftime("%d-%m-%Y"),
            "region": region,
            "product_category": product["category"],
            "product_name": product["name"],
            "quantity": quantity,
            "unit_price": unit_price,
            "total_price": total_price,
            "payment_method": payment_method
        }
        rows.append(row)
        df= pd.DataFrame(rows)
    return df

def main():
    df = generate_sales_data()
    df.to_csv(OUTPUT_PATH, index = False)
    print(f" Generaed sales data with {len(df)} rows and saved to: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()


