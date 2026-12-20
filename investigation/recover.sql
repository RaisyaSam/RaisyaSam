-- The approved correction replaces only the affected payments.
BEGIN;
DELETE FROM settlements WHERE id IN ('P041','P042');
INSERT INTO settlements
SELECT 'S'||id, id, sen FROM payments WHERE id IN ('P041','P042');
COMMIT;
