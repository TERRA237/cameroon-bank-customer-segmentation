-- RFM and customer analytics queries

-- 1. RFM table per customer
SELECT c.customer_id,
       c.city,
       CAST(JULIANDAY((SELECT MAX(tx_date) FROM transactions)) - JULIANDAY(MAX(t.tx_date)) AS INTEGER) AS recency_days,
       COUNT(t.tx_id)        AS frequency,
       SUM(t.amount_xaf)     AS monetary_xaf
FROM customers c
JOIN transactions t ON t.customer_id = c.customer_id
GROUP BY c.customer_id, c.city
ORDER BY monetary_xaf DESC;

-- 2. RFM quintile scores with NTILE (5 = best)
WITH rfm AS (
    SELECT customer_id,
           JULIANDAY((SELECT MAX(tx_date) FROM transactions)) - JULIANDAY(MAX(tx_date)) AS recency_days,
           COUNT(*) AS frequency,
           SUM(amount_xaf) AS monetary_xaf
    FROM transactions
    GROUP BY customer_id
)
SELECT customer_id,
       6 - NTILE(5) OVER (ORDER BY recency_days)  AS r_score,
       NTILE(5) OVER (ORDER BY frequency)         AS f_score,
       NTILE(5) OVER (ORDER BY monetary_xaf)      AS m_score
FROM rfm;

-- 3. Channel mix by city
SELECT c.city,
       t.channel,
       COUNT(*) AS transactions,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY c.city), 1) AS pct_of_city
FROM transactions t
JOIN customers c ON c.customer_id = t.customer_id
GROUP BY c.city, t.channel
ORDER BY c.city, transactions DESC;

-- 4. Customers with no activity in the last 60 days (win-back list)
SELECT c.customer_id, c.city, MAX(t.tx_date) AS last_tx
FROM customers c
LEFT JOIN transactions t ON t.customer_id = c.customer_id
GROUP BY c.customer_id, c.city
HAVING last_tx IS NULL OR last_tx < DATE((SELECT MAX(tx_date) FROM transactions), '-60 days')
ORDER BY last_tx;

-- 5. Monthly transaction value and month-on-month growth
WITH m AS (
    SELECT SUBSTR(tx_date, 1, 7) AS month, SUM(amount_xaf) AS value_xaf
    FROM transactions
    GROUP BY month
)
SELECT month, value_xaf,
       ROUND(100.0 * (value_xaf - LAG(value_xaf) OVER (ORDER BY month)) / LAG(value_xaf) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM m
ORDER BY month;
