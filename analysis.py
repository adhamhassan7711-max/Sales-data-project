"""Clean the raw sales data and draw the charts."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/sales_raw.csv", parse_dates=["date"])
raw_rows = len(df)
df = df.drop_duplicates().copy()
duplicates = raw_rows - len(df)
df["city"] = df["city"].str.strip().str.title().fillna("Unknown")
df.loc[df["quantity"] <= 0, "quantity"] = float("nan")
filled = int(df["quantity"].isna().sum())
df["quantity"] = df["quantity"].fillna(df["quantity"].median()).astype(int)
df["revenue"] = df["quantity"] * df["unit_price"]
df.to_csv("data/sales_clean.csv", index=False)
print(f"raw={raw_rows} duplicates={duplicates} quantities_filled={filled} clean={len(df)}")

def save(data, kind, title, name):
    plt.figure(figsize=(8, 4.5))
    data.plot(kind=kind)
    plt.title(title); plt.xlabel(""); plt.ylabel("Revenue")
    plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=150); plt.close()

monthly = df.groupby(df["date"].dt.month)["revenue"].sum()
by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
by_city = df.groupby("city")["revenue"].sum().sort_values(ascending=False)
save(monthly, "line", "Monthly revenue (2025)", "monthly_revenue")
save(by_product, "bar", "Revenue by product", "revenue_by_product")
save(by_city, "bar", "Revenue by city", "revenue_by_city")
print(by_product, by_city, monthly, sep="\n")

# One-page dashboard
fig, ax = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle(f"Sales Dashboard 2025 (synthetic data) - Total revenue: {df['revenue'].sum():,}", fontsize=15)
monthly.plot(ax=ax[0, 0], marker="o", title="Monthly revenue")
by_product.plot(kind="bar", ax=ax[0, 1], title="Revenue by product")
by_city.plot(kind="bar", ax=ax[1, 0], title="Revenue by city")
by_product.plot(kind="pie", ax=ax[1, 1], autopct="%1.0f%%", title="Product share", ylabel="")
for a in ax.flat: a.set_xlabel("")
fig.tight_layout(); fig.savefig("dashboard.png", dpi=150)
