import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX

def forecast_climate(df, target_col='Temperature_C', periods_to_forecast=60):
    """
    Fit a SARIMAX model on the historical climate data to predict future trends.
    Returns a dataframe of historical and forecasted data concatenated.
    
    Parameters:
    df (pd.DataFrame): The original cleaned data containing a 'Date' and the target column.
    target_col (str): The column to forecast (e.g., 'Temperature_C').
    periods_to_forecast (int): Number of months to predict into the future (e.g., 60 = 5 years).
    """
    # Prepare time-series series
    ts = df.set_index('Date')[target_col]
    
    # We use order=(1,1,1) for AR, I, MA, and seasonal_order=(1,1,1,12) for yearly seasonality 
    # To keep execution fast on a web dashboard, we could use standard ARIMA(1,1,1) if dealing 
    # with smoothed/rolling averages, but SARIMAX handles the monthly seasonality directly.
    
    # Due to Streamlit load restrictions on large full-SARIMA fits, 
    # we will use a simpler approximation if full history is passed,
    # or limit training data to the last 15 years.
    train_ts = ts.tail(15 * 12) # Use the last 15 years to train to speed up computation
    
    # Fit the SARIMA Model
    # Note: These hyperparams are simplified for speed/demonstration in the dashboard
    model = SARIMAX(train_ts, order=(1, 1, 1), seasonal_order=(1, 1, 0, 12))
    model_fit = model.fit(disp=False)
    
    # Forecast future values
    forecast = model_fit.get_forecast(steps=periods_to_forecast)
    forecast_mean = forecast.predicted_mean
    conf_int = forecast.conf_int()
    
    # Create the forecast DataFrame
    future_dates = pd.date_range(start=train_ts.index[-1] + pd.Timedelta(days=1), 
                                 periods=periods_to_forecast, 
                                 freq='MS')
    
    df_forecast = pd.DataFrame({
        'Date': future_dates,
        f'{target_col}_Forecast': forecast_mean.values,
        'Lower_Bound': conf_int.iloc[:, 0].values,
        'Upper_Bound': conf_int.iloc[:, 1].values,
    })
    
    return df_forecast
