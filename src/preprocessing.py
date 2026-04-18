import pandas as pd

def load_and_clean_data(file_path):
    """
    Loads climate data from CSV, ensures datetime formatting,
    adds necessary date features, and computes rolling averages
    for smooth trend plotting.
    """
    df = pd.read_csv(file_path)
    
    # 1. Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])
    
    # 2. Extract features
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    
    # 3. Add rolling averages (12 months = 1 year) to smooth out seasonality
    df['Temp_Rolling_Avg'] = df['Temperature_C'].rolling(window=12).mean()
    df['Rain_Rolling_Avg'] = df['Rainfall_mm'].rolling(window=12).mean()
    df['CO2_Rolling_Avg'] = df['CO2_ppm'].rolling(window=12).mean()
    
    # Drop rows with NaN if strictly necessary, but for viz we can keep them 
    # and let Plotly handle missing rolling values at the start
    
    return df
