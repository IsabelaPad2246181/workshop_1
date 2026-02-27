from sqlalchemy import create_engine

def load_data(dim_candidate, dim_date, dim_location, dim_seniority, dim_technology, fact_app, db_url):
    print("Starting Data Warehouse load...")
    engine = create_engine(db_url)
    
    # Loasd Dimension Tables
    dim_candidate.to_sql('dim_candidate', engine, if_exists='append', index=False)
    dim_date.to_sql('dim_date', engine, if_exists='append', index=False)
    dim_location.to_sql('dim_location', engine, if_exists='append', index=False)
    dim_seniority.to_sql('dim_seniority', engine, if_exists='append', index=False)
    dim_technology.to_sql('dim_technology', engine, if_exists='append', index=False)
    
    # Load Fact Table
    fact_app.to_sql('fact_application', engine, if_exists='append', index=False)
    
    print("Data load completed successfully.")