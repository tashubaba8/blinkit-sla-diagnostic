# Blinkit Delivery SLA Diagnostic — Dashboard Specification

## 1. Dashboard Objective

The dashboard will help the Regional Operations Director monitor delivery performance against the 10-minute delivery promise and identify underperforming city, cluster, hour-band, and product-category segments.

## 2. Key Performance Indicators

| KPI | Definition |
|---|---|
| Overall SLA Compliance | Percentage of delivered orders completed within 10 minutes |
| Delivered Orders | Total orders with Delivered status |
| Cancelled Orders | Total orders with Cancelled status |
| Average Delivery Time | Average delivery minutes for delivered orders |
| Target Compliance | 80% for each cluster and hour band |

## 3. Dashboard Filters

- City: Mumbai / Bengaluru
- Cluster: Dark-store cluster
- Hour Band: Morning / Lunch / Afternoon / Evening
- Product Category
- Order Date

## 4. Recommended Visualisations

| Visual | Purpose |
|---|---|
| KPI Cards | Show overall compliance, delivered orders and average delivery time |
| Bar Chart | Compare SLA compliance across clusters |
| Heatmap | Highlight poor-performing cluster and hour-band combinations |
| Line Chart | Track daily SLA compliance over time |
| Bar Chart | Compare compliance by product category |
| Detail Table | Display the worst-performing delivery segments |

## 5. Priority Areas for Investigation

The initial SQL analysis identified these three worst-performing segments:

1. Bengaluru — Whitefield — Lunch: 42.63%
2. Mumbai — Andheri — Evening: 48.49%
3. Bengaluru — Koramangala — Evening: 59.54%

These segments should receive priority investigation.

## 6. Suggested Dashboard Layout

Top: KPI cards.

Middle: Cluster comparison and daily compliance trend.

Bottom: Cluster/hour-band heatmap, category comparison and worst-performing segments table.

## 7. Operational Actions

- Investigate staffing and order volume during weak hour bands.
- Review picking and packing delays at underperforming dark stores.
- Examine category-level preparation and handling delays.
- Monitor improvement against the 80% target.
- Review performance weekly with the Regional Operations Director.

## 8. Data Limitations

This project uses simulated exercise data, not actual Blinkit operational data. The dashboard should therefore be treated as an analytical demonstration rather than a representation of real company performance.