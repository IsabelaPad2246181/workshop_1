DROP TABLE IF EXISTS fact_application CASCADE;
DROP TABLE IF EXISTS dim_candidate CASCADE;
DROP TABLE IF EXISTS dim_date CASCADE;
DROP TABLE IF EXISTS dim_location CASCADE;
DROP TABLE IF EXISTS dim_seniority CASCADE;
DROP TABLE IF EXISTS dim_technology CASCADE;

-- 1. Candidate Dimension Table
CREATE TABLE dim_candidate (
    candidate_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(150) UNIQUE
);

-- 2. Date Dimension Table
CREATE TABLE dim_date (
    date_id SERIAL PRIMARY KEY,
    full_date DATE NOT NULL,
    day INT NOT NULL,
    month INT NOT NULL,
    month_name VARCHAR(20) NOT NULL,
    quarter VARCHAR(10) NOT NULL,
    year INT NOT NULL 
);

-- 3. Ubicación Dimension Table
CREATE TABLE dim_location (
    location_id SERIAL PRIMARY KEY,
    country VARCHAR(100) UNIQUE
);

-- 4. Seniority Dimension Table 
CREATE TABLE dim_seniority (
    seniority_id SERIAL PRIMARY KEY,
    seniority_level VARCHAR(50) NOT NULL UNIQUE
);

-- 5. Technology Dimension Table 
CREATE TABLE dim_technology (
    technology_id SERIAL PRIMARY KEY,
    technology_name VARCHAR(100) NOT NULL UNIQUE
);

-- 6. Fact Table: Application
CREATE TABLE fact_application (
    application_id SERIAL PRIMARY KEY,
    candidate_id INT NOT NULL REFERENCES dim_candidate(candidate_id),
    date_id INT NOT NULL REFERENCES dim_date(date_id),
    location_id INT NOT NULL REFERENCES dim_location(location_id),
    seniority_id INT NOT NULL REFERENCES dim_seniority(seniority_id),
    technology_id INT NOT NULL REFERENCES dim_technology(technology_id),
    
    yoe INT NOT NULL,  
    code_challenge_score INT NOT NULL,
    tech_interview_score INT NOT NULL,
    is_hired BOOLEAN NOT NULL
);