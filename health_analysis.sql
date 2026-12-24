USE health_monitor;

-- 1. Is the data complete?



-- 2. Most common illnesses
SELECT diagnosis, COUNT(*) AS total
FROM visits
GROUP BY diagnosis
ORDER BY total DESC;

-- 3. Visits by month
SELECT MONTH(visit_date) AS month_no, COUNT(*) AS total
FROM visits
GROUP BY month_no
ORDER BY month_no;

-- 4. Average waiting time by facility
SELECT facility, ROUND(AVG(wait_minutes), 1) AS avg_wait
FROM visits
GROUP BY facility
ORDER BY avg_wait DESC;

-- 5. Visits by age group
SELECT CASE
         WHEN age < 18 THEN 'Child'
         WHEN age < 60 THEN 'Adult'
         ELSE 'Older adult'
       END AS age_group,
       COUNT(*) AS total
FROM visits
GROUP BY age_group
ORDER BY total DESC;

-- 6. Star schema
USE health_monitor;

CREATE OR REPLACE VIEW fact_visits AS
SELECT visit_id, visit_date, region, facility, diagnosis, age, sex,
       wait_minutes,
       CASE WHEN age < 18 THEN 'Child'
            WHEN age < 60 THEN 'Adult'
            ELSE 'Older adult' END AS age_group
FROM visits;

CREATE OR REPLACE VIEW dim_region AS SELECT DISTINCT region FROM visits;
CREATE OR REPLACE VIEW dim_facility AS SELECT DISTINCT facility FROM visits;
CREATE OR REPLACE VIEW dim_diagnosis AS SELECT DISTINCT diagnosis FROM visits;

CREATE OR REPLACE VIEW dim_date AS
WITH RECURSIVE d AS (
    SELECT DATE('2025-01-01') AS full_date
    UNION ALL
    SELECT full_date + INTERVAL 1 DAY FROM d
    WHERE full_date < '2026-12-31'
)
SELECT full_date, YEAR(full_date) AS year_no,
       MONTH(full_date) AS month_no, MONTHNAME(full_date) AS month_name
FROM d;

SELECT COUNT(*) FROM fact_visits;