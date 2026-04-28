import pandas as pd
import random
from datetime import datetime, timedelta

rows = []

for i in range(100):
    rows.append({
        "customer_id": random.randint(1000, 2000),
        "loan_amount": random.randint(5000, 50000),
        "interest_rate": round(random.uniform(1.5, 5.0), 2),
        "status": random.choice(["approved", "pending", "rejected"]),
        "created_at": datetime.now() - timedelta(days=random.randint(0, 30))
    })

df = pd.DataFrame(rows)
df.to_csv("data/loans.csv", index=False)
print("Data generated!")
