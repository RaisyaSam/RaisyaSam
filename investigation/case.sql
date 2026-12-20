-- DuckDB. Integer sen. These two payments isolate the fault.
CREATE OR REPLACE TEMP TABLE payments AS
SELECT * FROM (VALUES ('P041',12500), ('P042',12500)) p(id,sen)
UNION ALL
-- 4,999 offsetting pairs of ordinary payments average RM125.
SELECT 'B'||i, CASE WHEN i%2=0 THEN 8500 ELSE 16500 END
FROM range(9998) t(i);

CREATE OR REPLACE TEMP TABLE settlements AS
SELECT 'S'||id AS payout, id, sen FROM payments WHERE id <> 'P041'
UNION ALL SELECT 'S-extra','P042',12500;

CREATE OR REPLACE TEMP VIEW controls AS
SELECT (SELECT count(*) FROM payments) AS expected_count,
       count(*) AS actual_count,
       (SELECT sum(sen) FROM payments) AS expected_sen,
       sum(sen) AS actual_sen, sum(sen)-(SELECT sum(sen) FROM payments) AS net_sen
FROM settlements;

CREATE OR REPLACE TEMP VIEW exceptions AS
WITH paid AS (
  SELECT id, count(*) AS payouts, sum(sen) AS received
  FROM settlements GROUP BY id
)
SELECT id, coalesce(payouts, 0) AS payouts,
       coalesce(received, 0) - coalesce(sen, 0) AS delta_sen
FROM payments FULL OUTER JOIN paid USING (id)
WHERE payouts IS DISTINCT FROM 1 OR sen IS DISTINCT FROM received;

SELECT * FROM controls;
SELECT * FROM exceptions ORDER BY id;
SELECT coalesce(sum(abs(delta_sen)),0) AS gross_sen FROM exceptions;
