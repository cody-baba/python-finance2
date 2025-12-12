from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf

app = FastAPI()

# Allow n8n (or browsers) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/quote/{symbol}")
def get_quote(symbol: str):
    t = yf.Ticker(symbol)
    info = t.info or {}
    return {
        "symbol": symbol,
        "current_price": info.get("currentPrice"),
        "previous_close": info.get("previousClose"),
        "day_high": info.get("dayHigh"),
        "day_low": info.get("dayLow")
    }

@app.get("/history/{symbol}")
def get_history(symbol: str, period: str = "5d"):
    t = yf.Ticker(symbol)
    hist = t.history(period=period)
    return {
        "symbol": symbol,
        "period": period,
        "history": hist.tail(5).to_dict()
    }
