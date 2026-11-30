SELECT oi.seller_id,
       s.seller_state,
       COUNT(DISTINCT oi.order_id) AS orders,
       ROUND(100.0 * COUNT(DISTINCT CASE
             WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
             THEN oi.order_id END) / COUNT(DISTINCT oi.order_id), 1) AS late_pct
FROM order_items oi
JOIN orders o  ON o.order_id = oi.order_id
JOIN sellers s ON s.seller_id = oi.seller_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY oi.seller_id, s.seller_state
HAVING COUNT(DISTINCT oi.order_id) >= 50
ORDER BY late_pct DESC
LIMIT 15;