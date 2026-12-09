import sqlite3
import csv
from pathlib import Path

folder = Path(__file__).parent
database = folder / "blinkit_sla.db"
output_folder = folder / "exports"
output_folder.mkdir(exist_ok=True)

conn = sqlite3.connect(database)

queries = {

"cluster_band_cells.csv": """
WITH cell_metrics AS (
    SELECT
        ds.city,
        ds.cluster,
        hb.band,
        ds.cluster || '-' || hb.band AS cell_label,
        COUNT(*) AS delivered_orders,
        SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
            AS within_sla_orders,
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
            / COUNT(*) AS raw_compliance_pct,
        AVG(o.delivery_minutes) AS raw_avg_minutes
    FROM orders o
    JOIN dark_stores ds ON o.store_id = ds.store_id
    JOIN hour_bands hb
        ON substr(o.order_ts, 12, 2) = hb.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY ds.city, ds.cluster, hb.band
    HAVING COUNT(*) >= 150
),
ranked AS (
    SELECT *,
        RANK() OVER (
            ORDER BY raw_compliance_pct ASC
        ) AS rank_overall
    FROM cell_metrics
)
SELECT
    city,
    cluster,
    band,
    cell_label,
    delivered_orders,
    within_sla_orders,
    ROUND(raw_compliance_pct, 2) AS compliance_pct,
    ROUND(raw_avg_minutes, 2) AS avg_minutes,
    rank_overall
FROM ranked
ORDER BY rank_overall;
""",

"daily_compliance.csv": """
SELECT
    order_date,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY order_date
ORDER BY order_date;
""",

"category_compliance.csv": """
SELECT
    category,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY category
ORDER BY compliance_pct ASC;
""",

"kpi_summary.csv": """
WITH dates AS (
    SELECT MIN(order_date) AS first_date,
           MAX(order_date) AS last_date
    FROM orders
),
daily AS (
    SELECT
        order_date,
        COUNT(*) AS delivered_orders,
        SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
            AS within_sla_orders
    FROM orders
    WHERE status = 'Delivered'
    GROUP BY order_date
)
SELECT
    ROUND(
        100.0 * SUM(within_sla_orders) / SUM(delivered_orders), 2
    ) AS overall_compliance_pct,

    ROUND(
        100.0 * SUM(
            CASE WHEN order_date <= date(first_date, '+6 days')
                 THEN within_sla_orders ELSE 0 END
        ) / SUM(
            CASE WHEN order_date <= date(first_date, '+6 days')
                 THEN delivered_orders ELSE 0 END
        ), 2
    ) AS first_7_days_pct,

    ROUND(
        100.0 * SUM(
            CASE WHEN order_date >= date(last_date, '-6 days')
                 THEN within_sla_orders ELSE 0 END
        ) / SUM(
            CASE WHEN order_date >= date(last_date, '-6 days')
                 THEN delivered_orders ELSE 0 END
        ), 2
    ) AS last_7_days_pct

FROM daily
CROSS JOIN dates;
""",

"focus_delivery_minutes.csv": """
WITH cells AS (
    SELECT
        ds.city,
        ds.cluster,
        hb.band,
        100.0 * SUM(
            CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END
        ) / COUNT(*) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds ON o.store_id = ds.store_id
    JOIN hour_bands hb
        ON substr(o.order_ts, 12, 2) = hb.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY ds.city, ds.cluster, hb.band
    HAVING COUNT(*) >= 150
),
ranked AS (
    SELECT *,
        RANK() OVER (
            PARTITION BY city ORDER BY compliance_pct ASC
        ) AS rank_in_city,
        RANK() OVER (
            ORDER BY compliance_pct DESC
        ) AS rank_best_overall
    FROM cells
),
chosen AS (
    SELECT city, cluster, band
    FROM ranked
    WHERE rank_in_city = 1

    UNION

    SELECT city, cluster, band
    FROM ranked
    WHERE rank_best_overall = 1
)
SELECT
    o.order_id,
    ds.city,
    ds.cluster,
    hb.band,
    o.delivery_minutes
FROM orders o
JOIN dark_stores ds ON o.store_id = ds.store_id
JOIN hour_bands hb
    ON substr(o.order_ts, 12, 2) = hb.hour_text
JOIN chosen c
    ON ds.city = c.city
   AND ds.cluster = c.cluster
   AND hb.band = c.band
WHERE o.status = 'Delivered'
ORDER BY ds.cluster, hb.band, o.order_id;
"""

}

for filename, query in queries.items():
    cursor = conn.execute(query)
    rows = cursor.fetchall()
    headers = [column[0] for column in cursor.description]

    filepath = output_folder / filename

    with open(filepath, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

    print(filename, "created:", len(rows), "data rows")

conn.close()

print("\nAll CSV exports completed!")