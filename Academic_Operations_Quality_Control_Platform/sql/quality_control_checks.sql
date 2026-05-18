-- Academic Operations Quality Control & Reporting Platform
-- Sample SQL checks for institutional data governance

-- 1. Duplicate student identifiers
SELECT
    student_id,
    COUNT(*) AS record_count
FROM academic_operations_records
GROUP BY student_id
HAVING COUNT(*) > 1;

-- 2. Missing or invalid term codes
SELECT *
FROM academic_operations_records
WHERE term_code IS NULL
   OR term_code NOT IN ('2025FA', '2026SP', '2026SU');

-- 3. Missing program or advisor data
SELECT *
FROM academic_operations_records
WHERE program_code IS NULL
   OR advisor_assigned IS NULL;

-- 4. Operational quality summary
SELECT
    program_code,
    COUNT(*) AS total_records,
    SUM(CASE WHEN advisor_assigned IS NULL THEN 1 ELSE 0 END) AS missing_advisor_count,
    SUM(CASE WHEN enrollment_status = 'Unknown' THEN 1 ELSE 0 END) AS unknown_status_count,
    SUM(CASE WHEN credit_hours = 0 THEN 1 ELSE 0 END) AS zero_credit_count
FROM academic_operations_records
GROUP BY program_code
ORDER BY missing_advisor_count DESC;
