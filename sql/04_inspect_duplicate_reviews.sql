SELECT order_id, review_id, review_score,
       review_creation_date, review_answer_timestamp
FROM order_reviews
WHERE order_id IN (
    SELECT order_id
    FROM order_reviews
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
ORDER BY order_id, review_creation_date
LIMIT 20;