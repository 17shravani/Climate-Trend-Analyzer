import pandas as pd
import numpy as np
import os

def generate_climate_data(output_path="data/synthetic_climate_data.csv"):
    """
    Generates 50 years of realistic monthly climate data.
    Includes natural seasonality, a long-term global warming trend,
    anomalies (extreme weather events), and CO2 levels.
    """
    np.random.seed(42)
    
    # 50 years of monthly data
    years = 50
    dates = pd.date_range(start="1975-01-01", periods=years * 12, freq="MS")
    n = len(dates)
    
    # Base CO2 linearly increasing over time (approximate historical values ppm)
    co2_base = np.linspace(330, 420, n) + np.random.normal(0, 1, n)
    
    # Base Temperature with a slight exponential warming trend + seasonal sinusoidal wave
    time_index = np.arange(n)
    warming_trend = 0.015 * time_index + 0.00005 * (time_index ** 2)
    seasonality_temp = 10 * np.sin(2 * np.pi * time_index / 12)
    noise_temp = np.random.normal(0, 1.5, n)
    
    temperature = 14 + warming_trend + seasonality_temp + noise_temp
    
    # Base Rainfall with seasonality and some noise
    seasonality_rain = 50 * np.cos(2 * np.pi * time_index / 12)
    noise_rain = np.random.normal(0, 20, n)
    rainfall = 100 + seasonality_rain + noise_rain
    rainfall = np.clip(rainfall, 0, None) # No negative rainfall
    
    # Introduce anomalies (extreme heatwaves or droughts/floods)
    anomaly_indices = np.random.choice(n, size=int(n * 0.03), replace=False)
    for idx in anomaly_indices:
        # Extreme heat wave
        if np.random.rand() > 0.5:
            temperature[idx] += np.random.uniform(5, 8) 
            rainfall[idx] = max(0, rainfall[idx] - np.random.uniform(40, 80)) # Drought
        # Extreme flood / cold
        else:
            temperature[idx] -= np.random.uniform(4, 7)
            rainfall[idx] += np.random.uniform(100, 250)
            
    # Sea level rise (mm)
    sea_level = np.linspace(-50, 80, n) + np.random.normal(0, 2, n)
    
    df = pd.DataFrame({
        "Date": dates,
        "Temperature_C": temperature,
        "Rainfall_mm": rainfall,
        "CO2_ppm": co2_base,
        "Sea_Level_Rise_mm": sea_level
    })
    
    # Make sure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Data successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_climate_data("data/synthetic_climate_data.csv")
