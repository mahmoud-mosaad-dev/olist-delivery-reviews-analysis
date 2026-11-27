SELECT
    COUNT(*) AS review_rows,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS extra_reviews
FROM order_reviews;