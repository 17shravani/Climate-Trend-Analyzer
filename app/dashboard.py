import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
import sys

# Ensure src module can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.preprocessing import load_and_clean_data
from src.model_anomaly import detect_anomalies
from src.model_forecast import forecast_climate

# --- STREAMLIT PAGE CONFIG ---
st.set_page_config(
    page_title="Climate Trend Analyzer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR PREMIUM UI ---
st.markdown("""
    <style>
    .main {
        background-color: #0E1117;
    }
    h1, h2, h3 {
        color: #00D2D3 !important;
    }
    .metric-card {
        background-color: #1E2130;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    </style>
""", unsafe_allow_html=True)

# --- LOAD DATA ---
@st.cache_data
def load_data():
    file_path = os.path.join(os.path.dirname(__file__), "../data/synthetic_climate_data.csv")
    return load_and_clean_data(file_path)

df = load_data()

# --- SIDEBAR NAV ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3204/3204081.png", width=100)
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Select Module:", [
    "🌍 Executive Summary",
    "📈 Historical Trends & EDA",
    "⚠️ Extreme Weather (Anomalies)",
    "🔮 Future Forecasting"
])

# --- APP ROUTING ---

if menu == "🌍 Executive Summary":
    st.title("Climate Trend Analyzer - Executive Dashboard")
    st.write("An industry-grade analytical platform simulating global climate data to uncover warming trends, seasonal extremes, and predictive environmental patterns.")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    latest_temp = df['Temp_Rolling_Avg'].dropna().iloc[-1]
    base_temp = df['Temp_Rolling_Avg'].dropna().iloc[0]
    temp_diff = latest_temp - base_temp
    
    col1.metric("Current Global Temp Avg", f"{latest_temp:.2f} °C", f"{temp_diff:.2f} °C vs 1975", delta_color="inverse")
    
    latest_co2 = df['CO2_Rolling_Avg'].dropna().iloc[-1]
    co2_diff = latest_co2 - df['CO2_Rolling_Avg'].dropna().iloc[0]
    col2.metric("Atmospheric CO2", f"{latest_co2:.1f} ppm", f"+{co2_diff:.1f} ppm", delta_color="inverse")
    
    latest_sea = df['Sea_Level_Rise_mm'].iloc[-1]
    col3.metric("Sea Level Rise", f"{latest_sea:.1f} mm", "+130mm overall", delta_color="inverse")
    
    col4.metric("Dataset Size", f"{len(df)} Months", "50 Years")
    
    st.divider()
    
    st.subheader("At a Glance: The Warming Planet")
    fig = px.line(df, x='Date', y='Temp_Rolling_Avg', title="Smoothed Global Temperature (12-Month Moving Average)", color_discrete_sequence=['#FF4B4B'])
    st.plotly_chart(fig, use_container_width=True)

elif menu == "📈 Historical Trends & EDA":
    st.title("Exploratory Data Analysis")
    st.write("Analyze the historical data and correlation between different climate variables.")
    
    var_map = {"Temperature (°C)": "Temperature_C", "Rainfall (mm)": "Rainfall_mm", "CO2 Levels (ppm)": "CO2_ppm", "Sea Level (mm)": "Sea_Level_Rise_mm"}
    selected_var = st.selectbox("Select Variable to Explore", list(var_map.keys()))
    col = var_map[selected_var]
    
    # Time Series
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df[col], mode='lines', name='Monthly Value', opacity=0.3))
    if f"{col.split('_')[0]}_Rolling_Avg" in df.columns:
        fig.add_trace(go.Scatter(x=df['Date'], y=df[f"{col.split('_')[0]}_Rolling_Avg"], name='12-Month Rolling', line=dict(color='red', width=2)))
    
    fig.update_layout(title=f"Historical Trend: {selected_var}")
    st.plotly_chart(fig, use_container_width=True)
    
    # Correlation Heatmap
    st.subheader("Variable Correlation Map")
    numerical_df = df[['Temperature_C', 'Rainfall_mm', 'CO2_ppm', 'Sea_Level_Rise_mm']]
    corr = numerical_df.corr()
    fig_corr = px.imshow(corr, text_auto=True, aspect="auto", color_continuous_scale='RdBu_r', title="Pearson Correlation")
    st.plotly_chart(fig_corr, use_container_width=True)

elif menu == "⚠️ Extreme Weather (Anomalies)":
    st.title("AI-Powered Anomaly Detection")
    st.write("Using Machine Learning (**Isolation Forest**) to automatically flag statistically significant extreme weather events (e.g., severe heat waves, megadroughts, unprecedented rainfall).")
    
    with st.spinner("Training Isolation Forest Model on historical data..."):
        df_anomalies = detect_anomalies(df, contamination=0.03) # 3% extreme probability
        
    normal = df_anomalies[df_anomalies['Is_Anomaly'] == False]
    anomalies = df_anomalies[df_anomalies['Is_Anomaly'] == True]
    
    st.metric("Detected Extreme Events", len(anomalies))
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=normal['Date'], y=normal['Temperature_C'], mode='markers', name='Normal', marker=dict(color='gray', size=4, opacity=0.5)))
    fig.add_trace(go.Scatter(x=anomalies['Date'], y=anomalies['Temperature_C'], mode='markers', name='Anomaly (Extreme)', marker=dict(color='red', size=8, symbol='x')))
    
    fig.update_layout(title="Temperature Anomalies Over Time", xaxis_title="Date", yaxis_title="Temperature (°C)")
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Data Log: Flagged Extremes")
    st.dataframe(anomalies[['Date', 'Temperature_C', 'Rainfall_mm', 'Anomaly_Score']].sort_values(by='Date', ascending=False))

elif menu == "🔮 Future Forecasting":
    st.title("Predictive Climate Modeling")
    st.write("Using Statistical Time-Series Modeling (**SARIMAX**) to forecast future temperature trends based on historical patterns and seasonality.")
    
    target = 'Temperature_C'
    years_to_forecast = st.slider("Select Forecast Horizon (Years)", 1, 10, 5)
    
    if st.button("Run SARIMAX Forecast Engine"):
        with st.spinner(f"Fitting SARIMAX model and forecasting next {years_to_forecast} years... This might take a moment."):
            forecast_df = forecast_climate(df, target_col=target, periods_to_forecast=years_to_forecast*12)
            
            # Plot historical and forecast
            fig = go.Figure()
            # Plot last 10 years of historical for context
            hist = df.tail(10*12)
            fig.add_trace(go.Scatter(x=hist['Date'], y=hist[target], mode='lines', name='Historical', line=dict(color='blue')))
            
            # Plot forecast mean
            fig.add_trace(go.Scatter(x=forecast_df['Date'], y=forecast_df[f'{target}_Forecast'], mode='lines', name='Forecast', line=dict(color='orange', width=2, dash='dash')))
            
            # Confidence Interval
            fig.add_trace(go.Scatter(
                x=list(forecast_df['Date']) + list(forecast_df['Date'])[::-1],
                y=list(forecast_df['Upper_Bound']) + list(forecast_df['Lower_Bound'])[::-1],
                fill='toself',
                fillcolor='rgba(255,165,0,0.2)',
                line=dict(color='rgba(255,255,255,0)'),
                showlegend=True,
                name='95% Confidence Interval'
            ))
            
            fig.update_layout(title="Global Temperature Forecast (SARIMAX)", xaxis_title="Date", yaxis_title="Temperature (°C)")
            st.plotly_chart(fig, use_container_width=True)
            
            st.success("Forecast generation complete!")
