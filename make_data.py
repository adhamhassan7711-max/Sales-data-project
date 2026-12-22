"""Generate a synthetic, deliberately messy sales dataset."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 500
prices = {"Laptop": 900, "Phone": 500, "Tablet": 300, "Headphones": 60, "Monitor": 200}
prod = rng.choice(list(prices), n)
df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "date": (pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), "D")).strftime("%Y-%m-%d"),
    "city": rng.choice(["Cairo", "Alexandria", "Giza", "Mansoura"], n, p=[.45, .25, .2, .1]),
    "product": prod,
    "quantity": rng.integers(1, 6, n).astype(float),
    "unit_price": [prices[p] for p in prod],
})
df.loc[rng.choice(n, 25, False), "quantity"] = np.nan
df.loc[rng.choice(n, 20, False), "city"] = None
i = rng.choice(n, 40, False); df.loc[i, "city"] = df.loc[i, "city"].str.upper() + "  "
df.loc[rng.choice(n, 8, False), "quantity"] = -1
pd.concat([df, df.sample(15, random_state=1)]).to_csv("data/sales_raw.csv", index=False)
