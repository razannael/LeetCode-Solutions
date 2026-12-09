SELECT
    p.product_name,
    t.unit
FROM (
    SELECT
        product_id,
        SUM(unit) AS unit
    FROM Orders
    WHERE order_date >= '2020-02-01'
      AND order_date < '2020-03-01'
    GROUP BY product_id
    HAVING unit >= 100
) t
LEFT JOIN Products p
    ON t.product_id = p.product_id
ORDER BY t.unit;