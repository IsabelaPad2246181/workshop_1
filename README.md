# Workshop 1: Recruitment Data Pipeline & Analytics 

## Project Objective
The objective of this project is to automate the processing of candidate data, transforming raw records (CSV) into actionable business intelligence. A robust **ETL (Extract, Transform, Load)** process was implemented to populate a **local PostgreSQL Data Warehouse**, enabling the creation of strategic KPIs visualized through a **Power BI** dashboard.

---

## Dimensional Modeling: Star Schema
To optimize analytical queries and reporting performance, a **Star Schema** was designed. This architecture separates descriptive attributes from quantifiable facts, facilitating efficient data aggregation.

### Grain Definition
The **grain** of the fact table is defined as **one row per individual job application** submitted by a candidate. This allows for atomic-level analysis of every selection process.

### Star Schema Components
* **Fact Table (`fact_application`)**: Stores performance metrics such as test scores, years of experience (YOE), and the hiring status (`is_hired`).
* **Dimension Tables**:
    * `dim_candidate`: Unique contact and personal information.
    * `dim_date`: Temporal attributes including day, month, year, and quarter.
    * `dim_location`: Geographic distribution (Country).
    * `dim_seniority`: Role experience levels.
    * `dim_technology`: Technical areas or applied stacks.

---

## ETL Logic
The pipeline is modularized into three main Python components:

1.  **Extract (`extract.py`)**: Loads raw data from a 50,000-row CSV file using the `pandas` library.
2.  **Transform (`transform.py`)**:
    * **Data Cleaning**: Handles null values and converts data types (e.g., converting Application Date to datetime objects).
    * **Business Rule**: A candidate is flagged as **"Hired"** (`is_hired = True`) only if their `Code Challenge Score` $\ge 7$ **AND** their `Technical Interview Score` $\ge 7$.
    * **Modeling**: Generates unique **Surrogate Keys** (including `application_id` for the fact table) to maintain relational integrity.
3.  **Load (`load.py`)**: Efficiently uploads the processed DataFrames into the PostgreSQL/Supabase instance using `SQLAlchemy` and `psycopg2`.
    * **Security**: Uses environment variables (`.env`) to protect sensitive database credentials.

---

## Data Quality Assumptions
* **Uniqueness**: The email address is treated as the unique identifier for candidates within the dimension.
* **Integrity**: Null values in interview scores or years of experience are filled with `0` to prevent calculation bias in averages.
* **Consistency**: All dates are standardized to the Python `datetime` format to ensure seamless loading into the time dimension.


---
## Technical Challenges & Architectural Decisions
During development, several integration challenges defined the final architecture:

* **Supabase & Looker Studio**: A cloud migration to Supabase was initially attempted. However, due to SSL certificate restrictions and connection blocks from Looker Studio (Cloud) towards external databases, a **Local-to-Local** architecture was maintained to ensure pipeline stability.
* **Metabase vs. Power BI**: Metabase was explored as an alternative (requiring a Java 21 update) for its simplicity in quick querying. Ultimately, **Power BI** was selected to leverage its advanced capabilities for complex KPI creation, such as Conversion % and Year-over-Year trends.


---
**Business Intelligence (SQL Views)**
* To populate the dashboard, views were created in PostgreSQL that pre-calculate the KPIs. This ensures that the business logic is centralized in the database.
**e.g.** --1. Hires by Technology
CREATE OR REPLACE VIEW kpi_hires_by_technology AS
SELECT 
    t.technology_name, 
    COUNT(f.application_id) AS total_hires
FROM fact_application f
JOIN dim_technology t ON f.technology_id = t.technology_id
WHERE f.is_hired = TRUE
GROUP BY t.technology_name
ORDER BY total_hires DESC;

---

## Business Insights & Conclusions

### 1. Talent Experience & Geographic Trends
* Over **65%** of hires belong to the **"10+ Expert"** category, indicating a company strategy focused on senior talent acquisition.
    *Brazil shows the most consistent hiring trend over the years compared to Colombia and Ecuador, peaking around 2018-2019.
    

### 2. Tech Stack & Recruitment Funnel
**Game Development** and **DevOps** are the leading technologies in terms of successful hires, surpassing 450+ placements each.
    * While applicant volume remains high (~7k per seniority level), the hiring rate is highly selective, strictly adhering to the "Double 7" score rule.

---

## 🚀 How to Run the Project
1.  **Clone the repository**.
2.  **Configure Environment Variables**: Create a `.env` file in the root directory with your connection string:
    `DB_URL=postgresql://user:password@host:5432/postgres`
3.  **Install Dependencies**: 
    `pip install pandas sqlalchemy psycopg2 python-dotenv`
4.  **Execute the Pipeline**: Run the main orchestration file:
    `python main.py`
5.  **SQL KPIs**: Once data is loaded, execute the view creation scripts in your SQL editor to enable the KPIs.
6.  **Power BI**: Connect Power BI to your Supabase instance to refresh the dashboard.

---

## Example Outputs
* **PostgreSQL Views**: Specific views were created (e.g., `kpi_hires_by_technology`) to ensure calculation logic resides within the database.
* **Power BI Dashboard**: An interactive visual interface allowing stakeholders to filter data by country, technology, and seniority.