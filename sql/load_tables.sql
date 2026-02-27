-- This file validates that the load performed by Python (SQLAlchemy) was successful.
-- The following queries are quality assurance (QA) checks:

SELECT COUNT(*) AS total_candidates FROM dim_candidate;
SELECT COUNT(*) AS total_applications FROM fact_application;