# Sales Forecasting System

## Objective
This project builds an end-to-end time series forecasting system to predict future sales for different states using historical sales data.

## Features
- Data preprocessing
- Missing date handling
- Feature engineering
- Multiple forecasting models
- Model comparison
- REST API deployment using FastAPI

## Models Implemented
1. ARIMA
2. Prophet
3. XGBoost
4. LSTM

## Feature Engineering
- Lag features
- Rolling mean
- Rolling standard deviation
- Month and year features

## Evaluation Metrics
- MAE
- RMSE

## Best Performing Model
ARIMA achieved the best forecasting performance on the dataset.

## API Endpoints

### Home Endpoint
GET /

### Forecast Endpoint
GET /forecast/{state}

## Technologies Used
- Python
- Pandas
- Scikit-learn
- XGBoost
- TensorFlow
- FastAPI
- Prophet
- Statsmodels

## Output
The API returns forecasted sales values for a selected state.