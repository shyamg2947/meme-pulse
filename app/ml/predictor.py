from app.database.session import SessionLocal
from app.models.db_models import CoinMetrics

def predict_signal(coin: str) -> dict:
    db = SessionLocal()
    try:
        metric = db.query(CoinMetrics).filter(CoinMetrics.coin == coin).first()
        if not metric:
            return {"coin": coin, "signal": "HOLD", "confidence": 0.5}

        sent  = metric.avg_sentiment or 0
        vol   = metric.sentiment_volatility or 0
        risk  = metric.risk_score or 50

        if sent > 0.3 and risk < 40:
            signal, confidence = "STRONG BUY",  0.90
        elif sent > 0.2:
            signal, confidence = "BUY",          0.75
        elif sent < -0.3 and risk > 60:
            signal, confidence = "STRONG SELL",  0.88
        elif sent < -0.2:
            signal, confidence = "SELL",         0.72
        else:
            signal, confidence = "HOLD",         0.60

        return {
            "coin":       coin,
            "signal":     signal,
            "confidence": confidence,
            "sentiment":  round(sent, 3),
            "volatility": round(vol, 3),
            "risk":       risk,
        }
    finally:
        db.close()
