# Blinkit Delivery SLA Diagnostic

## Project Overview
An end-to-end data analytics project designed to diagnose delivery SLA performance using a simulated dataset inspired by a quick-commerce business scenario.

The project investigates factors affecting the 10-minute delivery promise across cities, dark-store clusters, hour bands, and product categories.

## Business Problem
The regional operations team wants to understand why the percentage of orders delivered within the 10-minute promise is declining in Mumbai and Bengaluru.

## Project Objectives
- Measure 10-minute delivery SLA compliance.
- Identify underperforming dark-store clusters.
- Analyze performance by hour band.
- Compare delivery performance across product categories.
- Identify the three worst-performing segments.
- Provide actionable operational recommendations.

## Tools & Technologies
- Python – Dataset generation and automation
- SQLite – Database management
- SQL – Data analysis and segmentation
- CSV – Data exports
- Spreadsheet analysis – Statistical investigation and reporting
- GitHub – Project documentation and version control

## Project Structure
- `generate_data.py` – Generates the simulated dataset.
- `blinkit_sla.db` – SQLite database.
- `verify.sql` – Database verification.
- `01_foundations.sql` – SQL fundamentals.
- `02_aggregation_joins.sql` – Aggregation and joins.
- `03_segments.sql` – Segment-level analysis.
- `04_trend.sql` – Trend analysis.
- `exports/` – CSV analysis outputs.
- `docs/` – Project requirements, dashboard specification, management report and workflow documentation.

## Key Analysis Areas
1. Overall SLA compliance.
2. City-level performance.
3. Dark-store cluster performance.
4. Hour-band performance.
5. Product-category performance.
6. Three worst-performing segments.

## Dashboard Specification
The proposed dashboard focuses on SLA compliance, trends, dark-store performance, hour-band analysis and product-category comparisons.

See `docs/dashboard_spec.md`.

## Important Note
This is a simulated analytical exercise. The dataset does not represent actual Blinkit operational data.

## Author
Data Analytics Project – Blinkit Delivery SLA Diagnostic
