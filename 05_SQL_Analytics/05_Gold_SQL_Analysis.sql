
-- View Gold table

SELECT *
FROM workspace.default.gold_ecommerce;


-- Total cart value by country

SELECT
    country,
    SUM(total) AS total_cart_value
FROM workspace.default.gold_ecommerce
GROUP BY country
ORDER BY total_cart_value DESC;


-- Top 5 products by total quantity

SELECT
    product_name,
    SUM(quantity) AS total_quantity
FROM workspace.default.gold_ecommerce
GROUP BY product_name
ORDER BY total_quantity DESC
LIMIT 5;


-- Top 5 cities by number of cart items

SELECT
    city,
    COUNT(product_id) AS total
FROM workspace.default.gold_ecommerce
GROUP BY city
ORDER BY total DESC
LIMIT 5;


-- Average user age by country

SELECT
    address.country AS country,
    ROUND(AVG(age), 2) AS avg_age
FROM workspace.default.silver_users
GROUP BY address.country
ORDER BY avg_age DESC;


-- Top 5 product categories by total quantity

SELECT
    p.category,
    SUM(g.quantity) AS total
FROM workspace.default.gold_ecommerce g
JOIN workspace.default.silver_products p
    ON g.product_id = p.id
GROUP BY p.category
ORDER BY total DESC
LIMIT 5;


-- Total unique carts

SELECT
    COUNT(DISTINCT cart_id) AS total_carts
FROM workspace.default.gold_ecommerce;


-- Top 10 users by total cart value

SELECT
    userId,
    SUM(total) AS total
FROM workspace.default.gold_ecommerce
GROUP BY userId
ORDER BY total DESC
LIMIT 10;


-- Check duplicate cart-product combinations

SELECT
    cart_id,
    product_id,
    COUNT(*) AS record_count
FROM workspace.default.gold_ecommerce
GROUP BY cart_id, product_id
HAVING COUNT(*) > 1;


-- Top 10 products by average price

SELECT
    product_name,
    ROUND(AVG(price), 2) AS avg
FROM workspace.default.gold_ecommerce
GROUP BY product_name
ORDER BY avg DESC
LIMIT 10;


-- Total cart value by city

SELECT
    city,
    ROUND(SUM(total), 2) AS total_cart_value
FROM workspace.default.gold_ecommerce
GROUP BY city
ORDER BY total_cart_value DESC;


-- 10 products with lowest stock

SELECT
    product_name,
    category,
    stock
FROM workspace.default.silver_products
ORDER BY stock ASC
LIMIT 10;


-- Validate record counts across all layers

SELECT 'bronze_products' AS table_name, COUNT(*) AS total_records
FROM workspace.default.bronze_products

UNION ALL

SELECT 'bronze_users', COUNT(*)
FROM workspace.default.bronze_users

UNION ALL

SELECT 'bronze_carts', COUNT(*)
FROM workspace.default.bronze_carts

UNION ALL

SELECT 'silver_products', COUNT(*)
FROM workspace.default.silver_products

UNION ALL

SELECT 'silver_users', COUNT(*)
FROM workspace.default.silver_users

UNION ALL

SELECT 'silver_carts', COUNT(*)
FROM workspace.default.silver_carts

UNION ALL

SELECT 'gold_ecommerce', COUNT(*)
FROM workspace.default.gold_ecommerce;
