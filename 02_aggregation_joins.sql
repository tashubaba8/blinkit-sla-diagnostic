-- 1. Overall delivery SLA compliance
SELECT
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        AS within_sla_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered';


-- 2. City-wise SLA compliance
SELECT
    ds.city,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders o
JOIN dark_stores ds ON o.store_id = ds.store_id
WHERE o.status = 'Delivered'
GROUP BY ds.city
ORDER BY compliance_pct DESC;


-- 3. Cluster-wise SLA compliance
SELECT
    ds.city,
    ds.cluster,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders o
JOIN dark_stores ds ON o.store_id = ds.store_id
WHERE o.status = 'Delivered'
GROUP BY ds.city, ds.cluster
ORDER BY compliance_pct ASC;


-- 4. Hour-band SLA compliance
SELECT
    hb.band,
    COUNT(*) AS delivered_orders,
    ROUND(
        100.0 * SUM(CASE WHEN o.delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM orders o
JOIN hour_bands hb
    ON substr(o.order_ts, 12, 2) = hb.hour_text
WHERE o.status = 'Delivered'
GROUP BY hb.band
ORDER BY compliance_pct ASC;


-- 5. Category-wise SLA compliance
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
HAVING COUNT(*) > 1000
ORDER BY compliance_pct ASC;


-- 6. Dark-store order counts, including stores with zero orders
SELECT
    ds.store_id,
    ds.store_name,
    ds.city,
    ds.cluster,
    COUNT(o.order_id) AS total_orders
FROM dark_stores ds
LEFT JOIN orders o ON ds.store_id = o.store_id
GROUP BY
    ds.store_id,
    ds.store_name,
    ds.city,
    ds.cluster
ORDER BY total_orders ASC;