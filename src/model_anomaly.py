import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df, columns=['Temperature_C', 'Rainfall_mm'], contamination=0.03):
    """
    Applies the Isolation Forest clustering algorithm to detect
    extreme weather events (anomalies) based on temperature and rainfall.
    
    contamination: The expected proportion of outliers (default 3%)
    """
    # Create a copy so we don't modify the original prematurely
    data = df.copy()
    
    # Initialize Isolation Forest
    iso_forest = IsolationForest(n_estimators=100, 
                                 contamination=contamination, 
                                 random_state=42)
    
    # Fit and predict (-1 signifies anomaly, 1 signifies normal)
    data['Anomaly_Score'] = iso_forest.fit_predict(data[columns])
    
    # Map back to a simple boolean flag
    data['Is_Anomaly'] = data['Anomaly_Score'] == -1
    
    return data
