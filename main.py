import os
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from dotenv import load_dotenv

load_dotenv()

# PostgreSQL configuration (the rest is in a .env file)
DB_URL = os.getenv("DB_URL")
CSV_PATH = "data/raw/candidates.csv"

if __name__ == "__main__":
    # 1. Extract 
    raw_data = extract_data(CSV_PATH)
    
    # 2. Transform 
    dim_cand, dim_date, dim_loc, dim_sen, dim_tech, fact_app = transform_data(raw_data)
    
    # 3. Load 
    load_data(dim_cand, dim_date, dim_loc, dim_sen, dim_tech, fact_app, DB_URL)