-- 04_TREND: Daily delivery SLA performance

-- 1. Daily SLA compliance for all 28 days

SELECT
    order_date,
    COUNT(*) AS delivered_orders,

    SUM(
        CASE
            WHEN delivery_minutes <= 10 THEN 1
            ELSE 0
        END
    ) AS within_sla_orders,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN delivery_minutes <= 10 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS compliance_pct

FROM orders

WHERE status = 'Delivered'

GROUP BY order_date

ORDER BY order_date;


-- 2. Compare first 7 days and last 7 days

WITH date_range AS (
    SELECT
        MIN(order_date) AS first_date,
        MAX(order_date) AS last_date
    FROM orders
),

period_summary AS (
    SELECT
        CASE
            WHEN o.order_date <= date(d.first_date, '+6 days')
                THEN 'First 7 Days'

            WHEN o.order_date >= date(d.last_date, '-6 days')
                THEN 'Last 7 Days'
        END AS period,

        COUNT(*) AS delivered_orders,

        SUM(
            CASE
                WHEN o.delivery_minutes <= 10 THEN 1
                ELSE 0
            END
        ) AS within_sla_orders

    FROM orders o
    CROSS JOIN date_range d

    WHERE o.status = 'Delivered'
      AND (
          o.order_date <= date(d.first_date, '+6 days')
          OR
          o.order_date >= date(d.last_date, '-6 days')
      )

    GROUP BY period
)

SELECT
    period,
    delivered_orders,
    within_sla_orders,

    ROUND(
        100.0 * within_sla_orders / delivered_orders,
        2
    ) AS compliance_pct

FROM period_summary

ORDER BY
    CASE period
        WHEN 'First 7 Days' THEN 1
        ELSE 2
    END;