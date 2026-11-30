WITH latest_review AS (
    SELECT order_id, review_score,
           ROW_NUMBER() OVER (
               PARTITION BY order_id
               ORDER BY review_creation_date DESC, review_answer_timestamp DESC
           ) AS rn
    FROM order_reviews
)
SELECT c.customer_state AS state,
       COUNT(*) AS orders,
       ROUND(100.0 * SUM(o.order_delivered_customer_date > o.order_estimated_delivery_date)
             / COUNT(*), 1) AS late_pct,
       ROUND(AVG(r.review_score), 2) AS avg_score,
       ROUND(100.0 * SUM(r.review_score <= 2) / COUNT(*), 1) AS bad_review_pct
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN latest_review r ON r.order_id = o.order_id AND r.rn = 1
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY c.customer_state
HAVING COUNT(*) >= 200
ORDER BY late_pct DESC;