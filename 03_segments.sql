-- 03_SEGMENTS: Cluster and hour-band analysis

WITH cell_metrics AS (
    SELECT
        ds.city,
        ds.cluster,
        hb.band,

        ds.cluster || '-' || hb.band AS cell_label,

        COUNT(*) AS delivered_orders,

        SUM(
            CASE
                WHEN o.delivery_minutes <= 10 THEN 1
                ELSE 0
            END
        ) AS within_sla_orders,

        100.0 * SUM(
            CASE
                WHEN o.delivery_minutes <= 10 THEN 1
                ELSE 0
            END
        ) / COUNT(*) AS raw_compliance_pct,

        AVG(o.delivery_minutes) AS raw_avg_minutes

    FROM orders o

    JOIN dark_stores ds
        ON o.store_id = ds.store_id

    JOIN hour_bands hb
        ON substr(o.order_ts, 12, 2) = hb.hour_text

    WHERE o.status = 'Delivered'

    GROUP BY
        ds.city,
        ds.cluster,
        hb.band

    HAVING COUNT(*) >= 150
),

ranked_cells AS (
    SELECT
        *,
        RANK() OVER (
            PARTITION BY city
            ORDER BY raw_compliance_pct ASC
        ) AS rank_in_city,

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

    rank_in_city,
    rank_overall

FROM ranked_cells

ORDER BY
    rank_overall,
    city,
    cluster,
    band;