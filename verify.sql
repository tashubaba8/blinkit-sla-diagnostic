-- Verify database tables and order counts

SELECT COUNT(*) AS total_dark_stores
FROM dark_stores;

SELECT COUNT(*) AS total_hour_bands
FROM hour_bands;

SELECT COUNT(*) AS total_orders
FROM orders;

SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;