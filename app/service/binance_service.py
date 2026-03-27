import requests
from app.core.config import BINANCE_BASE_URL, COINS

def fetch_prices():
    results = []
    for coin in COINS:
        symbol = f"{coin}USDT"
        try:
            ticker = requests.get(
                f"{BINANCE_BASE_URL}/ticker/24hr",
                params={"symbol": symbol}, timeout=5
            ).json()
            results.append({
                "coin":       coin,
                "price":      float(ticker.get("lastPrice", 0)),
                "volume":     float(ticker.get("quoteVolume", 0)),
                "change_pct": float(ticker.get("priceChangePercent", 0)),
            })
        except Exception as e:
            print(f"Binance error for {coin}: {e}")
    return results
