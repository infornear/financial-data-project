ๅๅfrom airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import psycopg2


def load_data():
    df = pd.read_csv('/opt/airflow/data/loans.csv')

    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow"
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

    # ป้องกันข้อมูลซ้ำ
    cur.execute("TRUNCATE TABLE loans;")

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


def check_data():
    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow"
    )

    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM loans")
    count = cur.fetchone()[0]

    if count == 0:
        raise Exception("No data found in loans table!")

    cur.close()
    conn.close()


def transform_data():
    conn = psycopg2.connect(
        host="postgres",
        database="airflow",
        user="airflow",
        password="airflow"
    )

    cur = conn.cursor()

    # recreate table
    cur.execute("""
    DROP TABLE IF EXISTS loan_summary;

    CREATE TABLE loan_summary AS
    SELECT 
        customer_id,
        COUNT(*) AS total_loans,
        SUM(loan_amount) AS total_amount,
        ROUND(AVG(loan_amount), 2) AS avg_loan
    FROM loans
    GROUP BY customer_id;
    """)

    conn.commit()
    cur.close()
    conn.close()


with DAG(
    dag_id="loan_etl_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    task_load = PythonOperator(
        task_id="load_to_postgres",
        python_callable=load_data
    )

    task_check = PythonOperator(
        task_id="check_data",
        python_callable=check_data
    )

    task_transform = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data
    )

    # flow
    task_load >> task_check >> task_transform
