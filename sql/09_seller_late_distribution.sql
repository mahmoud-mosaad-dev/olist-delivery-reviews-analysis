SELECT oi.seller_id,
       COUNT(DISTINCT oi.order_id) AS orders,
       COUNT(DISTINCT CASE
             WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
             THEN oi.order_id END) AS late_orders,
       ROUND(100.0 * COUNT(DISTINCT CASE
             WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
             THEN oi.order_id END) / COUNT(DISTINCT oi.order_id), 1) AS late_pct
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY oi.seller_id
HAVING COUNT(DISTINCT oi.order_id) >= 50;