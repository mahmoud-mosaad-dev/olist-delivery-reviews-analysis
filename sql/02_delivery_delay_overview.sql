SELECT
    COUNT(*) AS delivered_orders,
    SUM(order_delivered_customer_date IS NULL) AS missing_delivery_date,
    SUM(order_delivered_customer_date > order_estimated_delivery_date) AS late_orders,
    ROUND(100.0 * SUM(order_delivered_customer_date > order_estimated_delivery_date)
          / COUNT(order_delivered_customer_date), 2) AS late_pct,
    ROUND(AVG(julianday(order_delivered_customer_date)
              - julianday(order_purchase_timestamp)), 1) AS avg_delivery_days
FROM orders
WHERE order_status = 'delivered';