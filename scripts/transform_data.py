import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="airflow",
    user="airflow",
    password="airflow"
)

cur = conn.cursor()

# สร้าง table analytics
cur.execute("""
CREATE TABLE IF NOT EXISTS loan_summary AS
SELECT 
    customer_id,
    COUNT(*) AS total_loans,
    SUM(amount) AS total_amount,
    AVG(amount) AS avg_loan
FROM loans
GROUP BY customer_id;
""")

conn.commit()
cur.close()
conn.close()

print("Transformation done!")
