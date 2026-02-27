import pandas as pd

def extract_data(file_path):
    print("Starting data extraction...")
    df = pd.read_csv(file_path, sep=';') 
    print(f"Data extracted successfully. Total rows: {len(df)}")
    return df