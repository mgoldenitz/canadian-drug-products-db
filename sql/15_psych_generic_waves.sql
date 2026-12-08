-- New DINs in two waves named in the README: generic risperidone (N05AX08),
-- quetiapine (N05AH04) and olanzapine (N05AH03) in 2005-09, and
-- lisdexamfetamine (N06BA12) against all ADHD drugs (N06B) in 2020-24.
SELECT 'antipsychotic generics 2005-09' AS wave, COUNT(*) AS new_dins, NULL AS class_dins
FROM v_analysis
WHERE atc_code IN ('N05AX08', 'N05AH04', 'N05AH03') AND first_year BETWEEN 2005 AND 2009
UNION ALL
SELECT 'lisdexamfetamine 2020-24', SUM(atc_code = 'N06BA12'), COUNT(*)
FROM v_analysis
WHERE atc3 = 'N06B' AND first_year BETWEEN 2020 AND 2024;
