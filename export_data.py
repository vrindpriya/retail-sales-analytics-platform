import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:Hardikpathak%4033@localhost:5432/retail_sales_db"
)

query = "SELECT * FROM sales"

df = pd.read_sql(query, engine)

df.to_csv("data/retail_sales.csv", index=False)

print("Dataset exported successfully!")