# Sales Data Cleaning & Visualization

Synthetic (randomly generated) sales data for practice. It is not real business data.

## Cleaning steps
- Removed duplicate rows
- Trimmed and standardised city names; missing cities become "Unknown"
- Replaced missing or non-positive quantities with the median
- Added a `revenue` column

## Run
    pip install -r requirements.txt
    python make_data.py
    python analysis.py

## Dashboard (Python, matplotlib)
![Dashboard](dashboard.png)

## Charts
![Monthly](charts/monthly_revenue.png)
![Products](charts/revenue_by_product.png)
![Cities](charts/revenue_by_city.png)
