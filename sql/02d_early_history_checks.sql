-- Checks the early status history: products with a cancellation date up to
-- 1997 (all product classes), analysis-set products dated before 1996 that
-- were cancelled before 1996, and 1997 products in the analysis set by month.
SELECT 'cancelled' AS check_name,
    CASE WHEN substr(history_date, 1, 4) < '1996' THEN 'before 1996'
         ELSE substr(history_date, 1, 4) END AS period,
    COUNT(DISTINCT drug_code) AS products
FROM status
WHERE status LIKE 'CANCELLED%' AND substr(history_date, 1, 4) <= '1997'
GROUP BY period
UNION ALL
SELECT 'dated and cancelled before 1996', 'of ' || (SELECT COUNT(*) FROM v_analysis WHERE first_year < 1996),
    COUNT(DISTINCT a.drug_code)
FROM v_analysis a JOIN status s ON s.drug_code = a.drug_code
WHERE a.first_year < 1996 AND s.status LIKE 'CANCELLED%' AND substr(s.history_date, 1, 4) < '1996'
UNION ALL
SELECT 'first date in 1997', substr(first_date, 1, 7), COUNT(*)
FROM v_analysis
WHERE first_year = 1997
GROUP BY substr(first_date, 1, 7)
ORDER BY check_name, period;
