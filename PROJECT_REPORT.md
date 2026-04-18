# Data Science Project: Climate Trend Analyzer
**Author's Note:** This document compiles the complete A-P deliverables as requested for your real-world, industry-standard project.

---

## 🅰️ Project Explanation
**What is it in simple terms?**
The Climate Trend Analyzer is a smart digital notebook and dashboard that looks at 50 years of weather data—like temperature, rainfall, and CO2 levels—and uses artificial intelligence to find weird extreme weather events and predict what the temperature might be in the future.
**What is it in technical terms?**
An end-to-end Machine Learning pipeline and interactive analytical dashboard that digests multivariate time-series climatological data. It employs Exploratory Data Analysis (EDA) with rolling averages, Unsupervised Machine Learning (Isolation Forest) for automated anomaly (extreme event) detection, and Statistical Time Series Forecasting (SARIMAX) to extrapolate future trend lines.
**Why is it important? / Real World Use:**
Governments (NASA, UNEP) and Smart City Planners use such systems to prepare for sea-level rises and extreme drought risks. Agritech sectors use trend forecasting to secure crop yields, while the insurance sector utilizes anomaly detection to price climate risk variables into premiums.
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

---

## 🅴 Folder Structure
```text
Climate-Trend-Analyzer/
│
├── data/
│   └── synthetic_climate_data.csv    <- 50 years generated historical data
├── src/
│   ├── __init__.py
│   ├── data_generator.py             <- Simulates real-world climate mechanics
│   ├── preprocessing.py              <- Data cleaning and feature engineering
│   ├── model_anomaly.py              <- Isolation Forest logic 
│   └── model_forecast.py             <- SARIMAX prediction logic
├── app/
│   └── dashboard.py                  <- Streamlit UI with Plotly charts
├── README.md                         <- GitHub description
├── PROJECT_REPORT.md                 <- Full deliverable document
└── requirements.txt                  <- Python dependencies for pip install
```

---

## 🅵 Installation Steps

**Windows Installation:**
1. Open PowerShell.
2. `git clone <your-repo-link>`
3. `cd Climate-Trend-Analyzer`
4. `python -m venv venv`
5. `.\venv\Scripts\activate`
6. `pip install -r requirements.txt`

**Mac/Linux Installation:**
1. Open Terminal.
2. `git clone <your-repo-link>`
3. `cd Climate-Trend-Analyzer`
4. `python3 -m venv venv`
5. `source venv/bin/activate`
6. `pip install -r requirements.txt`

---

## 🅶 Full Code File-by-File
*(Note: Code files are already fully generated and placed in your local workspace inside `src/` and `app/` folders. Reference those for the executable versions.)*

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

---

## 🅹 GitHub Upload Steps
1. Create a repository on GitHub (Name: `Climate-Trend-Analyzer`).
2. Run via Terminal inside directory:
   - `git init`
   - `git add .`
   - `git commit -m "Initial commit: Climate architecture & ML pipelines"`
   - `git branch -M main`
   - `git remote add origin https://github.com/YourName/Climate-Trend-Analyzer.git`
   - `git push -u origin main`

---

## 🅺 README.md 
*(Generated in the root folder separately. It contains the refined recruiter-facing summaries.)*

---

## 🅻 Commit Strategy (7-Day Proof)
- **Day 1**: `Initial Setup: Env config and synthetic data pipeline creation`
- **Day 2**: `Data Preprocessing: Added rolling mean and datetime feature extractions`
- **Day 3**: `EDA: Initialized Plotly charting interfaces for historical tracking`
- **Day 4**: `ML Dev: Integrated Isolation Forest for extreme weather anomaly detection`
- **Day 5**: `AI Dev: Integrated SARIMAX time-series forecasting engine`
- **Day 6**: `UI/UX: Built Streamlit dark-mode premium dashboard interface`
- **Day 7**: `Docs: Finalized README and business logic documentation`

---

## 🅼 Screenshots/Proof Checklist
- [ ] **`dashboard_overview.png`**: The Executive Dashboard showing metric cards.
- [ ] **`eda_trends.png`**: The historical trendline with rolling averages.
- [ ] **`anomaly_detection.png`**: The scatter plot with red 'X' markers showing AI-detected extremes.
- [ ] **`forecast_chart.png`**: The orange dashed forecast line with shaded confidence intervals.
*Save these in an `/images/` folder on GitHub and link via `![Alt Text](images/filename.png)`.*

---

## 🅽 Resume/LinkedIn/Interview Section

**3 Resume Bullet Points:**
* Engineered a Time-Series Climate Data Analyzer using Python and Pandas, computing rolling averages and correlations over 600 monthly intervals.
* Architected an Unsupervised Machine Learning anomaly detection engine leveraging Isolation Forest to accurately flag extreme climatic events within historical datasets.
* Directed end-to-end deployment of an interactive Streamlit and Plotly dashboard, integrating SARIMAX statistical forecasting models to visualize future environmental metrics.

**Sample Interview Answer (How it handles missing data):**
"In this project, rather than dropping missing historical logs which disrupts time-series contiguity, I forward-filled or utilized median imputation during preprocessing, ensuring our SARIMAX forecasting engine didn't fail on null gaps."

---

## 🅾️ Future Improvements
- **Geospatial Expansion:** Integrate the Mapbox API to show temperature gradients on a 3D Earth model.
- **Deep Learning Upgrade:** Migrate the SARIMAX model to an LSTM Neural Network for potentially deeper pattern recognition.
- **Live IoT Pipeline:** Connect the dashboard to real-time `Open-Meteo` or `WeatherAPI` APIs for live data ingestion.

---

## 🅿️ Troubleshooting
- **Error:** `ModuleNotFoundError: No module named 'streamlit'`
  - *Solution:* Ensure you activated your `venv` before running `pip install -r requirements.txt`.
- **Error:** `statsmodels` failed to fit / LinAlgError
  - *Solution:* Sometimes time-series models crash on strict perfectly flat data; ensure the noise parameter in the data generator is acting properly.
- **Error:** GitHub push blocked by large CSV
  - *Solution:* Add `data/synthetic_climate_data.csv` to `.gitignore` if the CSV exceeds 100MB. (Ours is only ~20KB, so it is safe).
