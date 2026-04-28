import pandas as pd
import psycopg2

# load CSV
df = pd.read_csv("data/loans.csv")

# connect Postgres (docker)
conn = psycopg2.connect(
    host="localhost",
    database="airflow",
    user="airflow",
    password="airflow",
    port=5432
)

cur = conn.cursor()

# create table
cur.execute("""
CREATE TABLE IF NOT EXISTS loans (
    id SERIAL PRIMARY KEY,
    customer_id INT,
    loan_amount INT,
    interest_rate FLOAT,
    status TEXT,
    created_at TIMESTAMP
)
""")

# insert data
for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO loans (customer_id, loan_amount, interest_rate, status, created_at)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        int(row["customer_id"]),
        int(row["loan_amount"]),
        float(row["interest_rate"]),
        row["status"],
        row["created_at"]
    ))

conn.commit()
cur.close()
conn.close()

print("Data loaded to Postgres!")
