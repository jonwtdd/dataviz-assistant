import os
import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv(override=False)

engine = create_engine(os.getenv("DATABASE_URL"))

np.random.seed(42)
n = 500

regions = ["North", "South", "East", "West"]
products = ["Analytics Pro", "DataSync", "CloudVault", "InsightEngine", "StreamLine"]
reps = ["Alice", "Bob", "Carol", "David", "Emma", "Frank"]

df = pd.DataFrame({
    "date": pd.date_range(start="2023-01-01", periods=n, freq="D").to_list()[:n],
    "region": np.random.choice(regions, n),
    "product": np.random.choice(products, n),
    "sales_rep": np.random.choice(reps, n),
    "revenue": np.round(np.random.uniform(1000, 50000, n), 2),
    "units_sold": np.random.randint(1, 100, n),
    "discount_pct": np.round(np.random.uniform(0, 0.3, n), 2),
    "customer_type": np.random.choice(["Enterprise", "SMB", "Startup"], n),
})

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS sales"))
    conn.commit()

df.to_sql("sales", engine, if_exists="replace", index=False)
print(f"Seeded {len(df)} rows into the sales table.")

with engine.connect() as conn:
    result = conn.execute(text("SELECT COUNT(*) FROM sales"))
    print(f"Confirmed: {result.scalar()} rows in database")
