# Total Transactions
SELECT COUNT(*) AS total_transactions
FROM sales;

# Total Revenue
SELECT ROUND(SUM(total_sale), 2) AS total_revenue
FROM sales;

#Average order value
SELECT ROUND(AVG(total_sale), 2) AS average_order_value
FROM sales;

#Revenue by Category
SELECT
 category,
    ROUND(SUM(total_sale), 2) AS revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC;


#Monthly Revenue Trend
SELECT
    TO_CHAR(sale_date, 'YYYY-MM') AS month,
    ROUND(SUM(total_sale), 2) AS revenue
FROM sales
GROUP BY TO_CHAR(sale_date, 'YYYY-MM')
ORDER BY month;

#Top 10 Customers
SELECT
    customer_id,
    ROUND(SUM(total_sale), 2) AS total_spent
FROM sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

#Quantity Sold by Category
SELECT
    category,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY category
ORDER BY total_quantity DESC;


#Top 10 Highest Value Transactions
SELECT
    transaction_id,
    customer_id,
    category,
    total_sale
FROM sales
ORDER BY total_sale DESC
LIMIT 10;

#Running Revenue
SELECT
    sale_date,
    ROUND(SUM(total_sale), 2) AS daily_revenue,
    ROUND(
        SUM(SUM(total_sale)) OVER (ORDER BY sale_date),
        2
    ) AS cumulative_revenue
FROM sales
GROUP BY sale_date
ORDER BY sale_date;

#Rank Categories by Revenue
SELECT
    category,
    ROUND(SUM(total_sale), 2) AS revenue,
    RANK() OVER (
        ORDER BY SUM(total_sale) DESC
    ) AS category_rank
FROM sales
GROUP BY category;