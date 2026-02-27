import pandas as pd

def transform_data(df):
    """
    Performs cleaning, application of business rules and
    construction of the dimensional model (Star Schema).
    """
    print("Starting data transformation...")

    # 1. NULLS AND INCONSISTENCIES HANDLING 
    df.dropna(subset=['Email', 'Application Date', 'First Name', 'Last Name'], inplace=True)
    df['Application Date'] = pd.to_datetime(df['Application Date'])
    df['YOE'] = df['YOE'].fillna(0).astype(int)
    df['Code Challenge Score'] = df['Code Challenge Score'].fillna(0).astype(int)
    df['Technical Interview Score'] = df['Technical Interview Score'].fillna(0).astype(int)

    # 2. BUSINESS RULE: HIRED 
    df['is_hired'] = (df['Code Challenge Score'] >= 7) & (df['Technical Interview Score'] >= 7)

    # 3. CREATION OF DIMENSION TABLES AND SURROGATE KEYS 

    # Candidate Dimension - 
    dim_candidate = df[['First Name', 'Last Name', 'Email']].drop_duplicates(subset=['Email']).reset_index(drop=True)
    dim_candidate['candidate_id'] = dim_candidate.index + 1
    dim_candidate.rename(columns={'First Name': 'first_name', 'Last Name': 'last_name', 'Email': 'email'}, inplace=True)

    # Date Dimension (Grain: Day)
    dim_date = pd.DataFrame({'full_date': df['Application Date'].unique()})
    dim_date = dim_date.sort_values('full_date').reset_index(drop=True)
    dim_date['date_id'] = dim_date.index + 1
    dim_date['day'] = dim_date['full_date'].dt.day
    dim_date['month'] = dim_date['full_date'].dt.month
    dim_date['month_name'] = dim_date['full_date'].dt.month_name()
    dim_date['quarter'] = 'Q' + dim_date['full_date'].dt.quarter.astype(str)
    dim_date['year'] = dim_date['full_date'].dt.year

    # Location Dimension 
    dim_location = df[['Country']].drop_duplicates(subset=['Country']).reset_index(drop=True)
    dim_location['location_id'] = dim_location.index + 1
    dim_location.rename(columns={'Country': 'country'}, inplace=True)

    # Seniority Dimension 
    dim_seniority = df[['Seniority']].drop_duplicates(subset=['Seniority']).reset_index(drop=True)
    dim_seniority['seniority_id'] = dim_seniority.index + 1
    dim_seniority.rename(columns={'Seniority': 'seniority_level'}, inplace=True)

    # Technology Dimension 
    dim_technology = df[['Technology']].drop_duplicates(subset=['Technology']).reset_index(drop=True)
    dim_technology['technology_id'] = dim_technology.index + 1
    dim_technology.rename(columns={'Technology': 'technology_name'}, inplace=True)

    # 4. FACT TABLE CONSTRUCTION
    fact_app = df.merge(dim_candidate, left_on='Email', right_on='email') \
                 .merge(dim_date, left_on='Application Date', right_on='full_date') \
                 .merge(dim_location, left_on='Country', right_on='country') \
                 .merge(dim_seniority, left_on='Seniority', right_on='seniority_level') \
                 .merge(dim_technology, left_on='Technology', right_on='technology_name')

    fact_app = fact_app[[
        'candidate_id', 'date_id', 'location_id', 'seniority_id', 'technology_id',
        'YOE', 'Code Challenge Score', 'Technical Interview Score', 'is_hired'
    ]]
    
    fact_app.columns = [
        'candidate_id', 'date_id', 'location_id', 'seniority_id', 'technology_id',
        'yoe', 'code_challenge_score', 'tech_interview_score', 'is_hired'
    ]

    print(f"Successful transformation. Grain verified: {len(fact_app)} applications.")
    
    
    dim_candidate.to_csv('data/processed/dim_candidate.csv', index=False)
    dim_date.to_csv('data/processed/dim_date.csv', index=False)
    dim_location.to_csv('data/processed/dim_location.csv', index=False)
    dim_seniority.to_csv('data/processed/dim_seniority.csv', index=False)
    dim_technology.to_csv('data/processed/dim_technology.csv', index=False)
    fact_app.to_csv('data/processed/fact_application.csv', index=False)
    
    return dim_candidate, dim_date, dim_location, dim_seniority, dim_technology, fact_app