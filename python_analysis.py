import os
from dotenv import load_dotenv
from urllib.parse import quote_plus
import pandas as pd
from sqlalchemy import create_engine

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

df = pd.read_sql("SELECT * FROM sales;", engine)

print("✅ Data loaded successfully!")
# print(df.head())

print("=" * 60)                  #FIRST 5 ROWS
print("FIRST 5 ROWS")
print("=" * 60)
print(df.head())

print("\n" + "=" * 60)           #DATAFRAME INFO
print("DATAFRAME INFO")
print("=" * 60)
df.info()

print("\n" + "=" * 60)          #SUMMARY STATISTICS
print("SUMMARY STATISTICS")
print("=" * 60)
print(df.describe(include="all"))


print("\n" + "=" * 60)          #MISSING VALUES
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

print("\n" + "=" * 60)         #UNIQUE CATEGORIES
print("UNIQUE CATEGORIES")
print("=" * 60)
print(df["category"].unique())

