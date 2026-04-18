# Data Science Project: Climate Trend Analyzer
**Author's Note:** This document compiles the complete A-P deliverables as requested for your real-world, industry-standard project.
.
**Full Workflow:**
1. **Data Collection**: Sourcing 50-year dataset mapping metrics like Temp, Rain, CO2.
2. **Preprocessing**: Handling missing values, datetime scaling, and calculating 12-month rolling means.
3. **EDA**: Heatmaps and trendline plotting to quantify the macro-warming slope.
4. **Anomaly Detection**: Training an Isolation Forest on Temp + Rainfall distributions to identify statistical outliers (heatwaves, mega-floods).
5. **Forecasting**: Fitting a SARIMAX regression to predict multi-year time-horizon temperatures.
6. **Deploy / UI**: Wrapping the models into a reactive Streamlit web application.

---

## 🅱️ Tech Stack Options

- **Option A (Easiest)**: Excel/Google Sheets + simple trendlines. (Not for strong GitHub proof).
- **Option B (Intermediate)**: Jupyter Notebook + Pandas + Matplotlib. Basic static project.
- **Option C (Advanced - Industry Standard)**: Python, Pandas, Plotly (Interactive UI), Scikit-Learn (Isolation Forest), Statsmodels (SARIMAX), Streamlit. *GPU not needed.* 

---

## 🅲 Selected Best Approach
**Option C (Advanced)** is selected. It provides "extraordinary UI/UX" via Streamlit/Plotly while maintaining "error-free" simplicity because we simulate high-fidelity data. It incorporates Machine Learning (Anomalies) and Forecasting, ensuring this stands out in interviews over simple EDA projects.

---

## 🅳 Architecture
1. **Data Assimilation Engine**: Synthetic multi-variable climatic generator.
2. **Preprocessing Pipeline**: Cleanses raw structures into smoothed aggregated dataframes (`pandas`).
3. **Exploratory Analytics Module**: Computes Pearson correlation matrix and moving averages.
4. **Machine Learning Anomaly Engine**: Consumes historical metrics, scales data, evaluates via Isolation Forest.
5. **Time-Series Prediction Core**: Ingests historical data, determines AR/MA lags, models via SARIMAX, and projects intervals.
6. **Presentation Layer**: Streamlit dashboard dynamically interacting with the Backend pipelines.

*Data Flow Block Diagram:*
`[Raw Data CSV] -> [Preprocessing Script] -> [Memory DataFrame] -> (Split to EDA / Anomaly Model / Forecast Model) -> [Streamlit Render Layer] -> [User Display]`



-

---

## 🅷 Virtual Simulation Workflow
Since we cannot pull secure data from NASA on a whim without API keys, we used `data_generator.py`:
1. **Initialization:** Set 50 years of monthly datetime rows.
2. **Global Warming Slope:** Superimpose a rising curve polynomial on base temp metrics.
3. **Seasonality:** Add sinusoidal waves representing Summer/Winter fluctuations.
4. **Extreme Events Injection:** Randomly select 3% of dates and force extreme spikes (Heatwaves + Droughts).
5. **Output:** Saved as a raw CSV simulating a sophisticated environmental IoT sensor grid aggregate.

---

## 🅸 How to Run
1. Generate the data (already done if running my script, or type): `python src/data_generator.py`
2. Start the interactive dashboard: `streamlit run app/dashboard.py`
3. A local web server will launch at `http://localhost:8501`. 
4. **Success Output**: The Premium Dark-Themed Web App will load allowing real-time parameter tweaking.



## 🅾️ Future Improvements
- **Geospatial Expansion:** Integrate the Mapbox API to show temperature gradients on a 3D Earth model.
- **Deep Learning Upgrade:** Migrate the SARIMAX model to an LSTM Neural Network for potentially deeper pattern recognition.
- **Live IoT Pipeline:** Connect the dashboard to real-time `Open-Meteo` or `WeatherAPI` APIs for live data ingestion.


