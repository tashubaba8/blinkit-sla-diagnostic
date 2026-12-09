import sqlite3
import csv
import statistics
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, LineChart, Reference

folder = Path(__file__).parent
exports = folder / "exports"
db = folder / "blinkit_sla.db"

output = folder / "blinkit_sla_analysis.xlsx"

wb = Workbook()
wb.remove(wb.active)

def load_csv(filename, sheet_name):
    ws = wb.create_sheet(sheet_name)
    path = exports / filename

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            ws.append(row)

    return ws

# Import all five CSV files
kpi = load_csv("kpi_summary.csv", "KPI Summary")
cluster = load_csv("cluster_band_cells.csv", "Cluster Analysis")
daily = load_csv("daily_compliance.csv", "Daily Trend")
category = load_csv("category_compliance.csv", "Category Analysis")
focus = load_csv("focus_delivery_minutes.csv", "Focus Orders")

# Find the three worst-performing cells directly from SQLite
conn = sqlite3.connect(db)

worst_query = """
SELECT
    ds.city,
    ds.cluster,
    hb.band,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(
            CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END
        ) / COUNT(*), 2
    ) AS compliance_pct
FROM orders o
JOIN dark_stores ds ON o.store_id = ds.store_id
JOIN hour_bands hb
    ON substr(o.order_ts, 12, 2) = hb.hour_text
WHERE o.status = 'Delivered'
GROUP BY ds.city, ds.cluster, hb.band
HAVING COUNT(*) >= 150
ORDER BY compliance_pct ASC
LIMIT 3;
"""

worst_cells = conn.execute(worst_query).fetchall()

stats_ws = wb.create_sheet("Statistics")

stats_ws.append([
    "City", "Cluster", "Band", "Orders",
    "SLA Compliance %", "Mean Minutes", "Median Minutes",
    "Std Deviation", "Minimum", "Q1", "Q3", "Maximum"
])

for city, cluster_name, band, count, compliance in worst_cells:

    values = [
        row[0] for row in conn.execute("""
            SELECT o.delivery_minutes
            FROM orders o
            JOIN dark_stores ds ON o.store_id = ds.store_id
            JOIN hour_bands hb
                ON substr(o.order_ts, 12, 2) = hb.hour_text
            WHERE o.status = 'Delivered'
              AND ds.city = ?
              AND ds.cluster = ?
              AND hb.band = ?
            ORDER BY o.delivery_minutes
        """, (city, cluster_name, band)).fetchall()
    ]

    quartiles = statistics.quantiles(
        values, n=4, method="inclusive"
    )

    stats_ws.append([
        city,
        cluster_name,
        band,
        len(values),
        compliance,
        round(statistics.mean(values), 2),
        round(statistics.median(values), 2),
        round(statistics.stdev(values), 2),
        min(values),
        round(quartiles[0], 2),
        round(quartiles[2], 2),
        max(values)
    ])

conn.close()

# Format all worksheets
for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            "solid", fgColor="24476B"
        )
        cell.alignment = Alignment(
            horizontal="center", wrap_text=True
        )

    for column in ws.columns:
        letter = column[0].column_letter
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        ws.column_dimensions[letter].width = min(
            max(max_length + 3, 13), 30
        )

# Add a chart to the cluster analysis sheet
chart = BarChart()
chart.title = "SLA Compliance by Cluster and Hour Band"
chart.y_axis.title = "Compliance (%)"
chart.x_axis.title = "Delivery Segment"
chart.height = 9
chart.width = 18

data = Reference(
    cluster,
    min_col=7,
    min_row=1,
    max_row=cluster.max_row
)
labels = Reference(
    cluster,
    min_col=4,
    min_row=2,
    max_row=cluster.max_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(labels)
cluster.add_chart(chart, "K2")

# Add daily trend chart
line = LineChart()
line.title = "Daily SLA Compliance Trend"
line.y_axis.title = "Compliance (%)"
line.x_axis.title = "Date"
line.height = 9
line.width = 18

data = Reference(
    daily,
    min_col=3,
    min_row=1,
    max_row=daily.max_row
)
labels = Reference(
    daily,
    min_col=1,
    min_row=2,
    max_row=daily.max_row
)

line.add_data(data, titles_from_data=True)
line.set_categories(labels)
daily.add_chart(line, "E2")

# Save workbook
wb.save(output)

print("SUCCESS! Excel workbook created.")
print("File:", output)
print("Sheets:", len(wb.sheetnames))

for name in wb.sheetnames:
    print("-", name)