from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Sales Forecasting API is Running"
    }

@app.get("/forecast/{state}")
def forecast(state: str):

    return {
        "state": state,
        "best_model": "ARIMA",
        "forecast": [
            203165800,
            203402200,
            203290300,
            203343300,
            203318200,
            203410000,
            203500000,
            203620000
        ]
    }