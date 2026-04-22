import pandas as pd
from sqlalchemy import create_engine, text
import os

# loading the data from the cleaned csv file into clean_path.
BASE_DIR = os.getcwd()
clean_path = os.path.join(BASE_DIR, "Luxury_Housing_Cleaned.csv")
df = pd.read_csv(clean_path)

# print(df.head())

# Connecting mysql to python using sqlalchemy

engine = create_engine(
       "mysql+pymysql://root:root1702@localhost/luxury_housing?charset=utf8mb4")
echo=True  

# Loading the data into MySQL database using pandas(to_sql)
df.to_sql(
    name = "housing_sales",
    con = engine,
    if_exists = "replace",
    index = False,
    chunksize = 1000
)

print(f"  {len(df)} rows loaded into housing_sales table")