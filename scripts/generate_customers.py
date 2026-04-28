import pandas as pd
import random

data = []

for i in range(1000, 1020):
    data.append({
        "customer_id": i,
        "name": f"Customer_{i}",
        "age": random.randint(20, 60),
        "income": random.randint(20000, 100000),
        "segment": random.choice(["low", "mid", "high"])
    })

df = pd.DataFrame(data)
df.to_csv("data/customers.csv", index=False)
print("customers.csv created")
