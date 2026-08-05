import random
from datetime import datetime, timedelta
from faker import Faker
import psycopg2
import os
from dotenv import load_dotenv

fake = Faker()

# -----------------------------
# Database Connection
# -----------------------------
load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cur = conn.cursor()

categories = [
    "Electronics",
    "Clothing",
    "Grocery",
    "Beauty",
    "Sports",
    "Home & Kitchen"
]

for i in range(1, 1001):

    sale_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    sale_time = fake.time_object()

    customer_id = random.randint(1000, 9999)

    gender = random.choice(["Male", "Female"])

    age = random.randint(18, 65)

    category = random.choice(categories)

    quantity = random.randint(1, 5)

    price_per_unit = round(random.uniform(100, 5000), 2)

    cogs = round(quantity * price_per_unit, 2)

    total_sale = round(cogs * random.uniform(1.05, 1.25), 2)

    cur.execute("""
        INSERT INTO sales
        (
            transaction_id,
            sale_date,
            sale_time,
            customer_id,
            gender,
            age,
            category,
            quantity,
            price_per_unit,
            cogs,
            total_sale
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        i,
        sale_date,
        sale_time,
        customer_id,
        gender,
        age,
        category,
        quantity,
        price_per_unit,
        cogs,
        total_sale
    ))

conn.commit()

cur.close()
conn.close()

print(" 1000 records inserted successfully!")