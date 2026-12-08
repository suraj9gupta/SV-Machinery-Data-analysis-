-- 1. TOTAL REVENUE

SELECT
    SUM(Revenue) AS Total_Revenue
FROM sales;

-- 2. TOTAL PROFIT

SELECT
    SUM(Profit) AS Total_Profit
FROM sales;

-- 3. TOTAL ORDERS

SELECT
    COUNT(*) AS Total_Orders
FROM sales;

-- 4. REVENUE BY PRODUCT

SELECT
    p.Product_Name,
    p.Category,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY
    p.Product_Name,
    p.Category
ORDER BY Total_Revenue DESC;

-- 5. TOP 10 CUSTOMERS

SELECT
    c.Customer_Name,
    c.City,
    c.Province,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN customers c
    ON s.Customer_ID = c.Customer_ID
GROUP BY
    c.Customer_Name,
    c.City,
    c.Province
ORDER BY Total_Revenue DESC
LIMIT 10;

-- 6. REVENUE BY PROVINCE

SELECT
    c.Province,
    SUM(s.Revenue) AS Total_Revenue
FROM sales s
JOIN customers c
    ON s.Customer_ID = c.Customer_ID
GROUP BY c.Province
ORDER BY Total_Revenue DESC;

-- 7. PROFIT BY CATEGORY

SELECT
    p.Category,
    SUM(s.Revenue) AS Revenue,
    SUM(s.Cost) AS Cost,
    SUM(s.Profit) AS Profit
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY p.Category
ORDER BY Profit DESC;

-- 8. SERVICE STATUS

SELECT
    Status,
    COUNT(*) AS Number_of_Services
FROM services
GROUP BY Status
ORDER BY Number_of_Services DESC;

-- 9. SERVICES BY TYPE

SELECT
    Service_Type,
    COUNT(*) AS Number_of_Services,
    SUM(Service_Cost) AS Total_Cost,
    AVG(Service_Cost) AS Average_Cost
FROM services
GROUP BY Service_Type
ORDER BY Number_of_Services DESC;

-- 10. AVERAGE COMPLETION TIME

SELECT
    Service_Type,
    ROUND(AVG(Completion_Days), 2) AS Average_Completion_Days
FROM services
WHERE Status = 'Completed'
GROUP BY Service_Type
ORDER BY Average_Completion_Days DESC;