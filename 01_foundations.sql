-- 1. Find all Mumbai stores
SELECT *
FROM dark_stores
WHERE city = 'Mumbai';

-- 2. Find unique clusters
SELECT DISTINCT cluster
FROM dark_stores
ORDER BY cluster;

-- 3. Find stores whose names start with Powai
SELECT *
FROM dark_stores
WHERE store_name LIKE 'Powai%';

-- 4. Find the five slowest delivered orders
SELECT order_id, delivery_minutes
FROM orders
WHERE status = 'Delivered'
ORDER BY delivery_minutes DESC, order_id ASC
LIMIT 5;

-- 5. Find delivered orders taking between 11 and 15 minutes
SELECT order_id, delivery_minutes
FROM orders
WHERE status = 'Delivered'
AND delivery_minutes BETWEEN 11 AND 15;

-- 6. Find orders with missing delivery times
SELECT *
FROM orders
WHERE delivery_minutes IS NULL;

-- 7. Calculate minutes over the 10-minute SLA
SELECT
    order_id,
    delivery_minutes,
    delivery_minutes - 10 AS minutes_over_sla
FROM orders
WHERE status = 'Delivered';