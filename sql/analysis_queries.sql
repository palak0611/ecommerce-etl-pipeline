USE ecommerce_db;

-- 1. Top 10 products by value
SELECT p.title,
       SUM(i.quantity) AS units,
       SUM(i.discounted_total) AS total_value
FROM cart_items i
JOIN products p ON p.product_id = i.product_id
GROUP BY p.product_id, p.title
ORDER BY total_value DESC
LIMIT 10;

-- 2. Top 10 users by cart value
SELECT user_id,
       COUNT(*) AS total_carts,
       SUM(discounted_total) AS total_value
FROM carts
GROUP BY user_id
ORDER BY total_value DESC
LIMIT 10;

-- 3. Overall summary
SELECT COUNT(*) AS total_carts,
       ROUND(AVG(discounted_total), 2) AS average_cart_value,
       SUM(cart_total - discounted_total) AS total_discount
FROM carts;