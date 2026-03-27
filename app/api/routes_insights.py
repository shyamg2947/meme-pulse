from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.db_models import CoinMetrics

router = APIRouter()

@router.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    # Coins with hourly spike (mention_count_hour > 50) and positive sentiment
    alerts = db.query(CoinMetrics).filter(
        CoinMetrics.mention_count_hour > 50,
        CoinMetrics.avg_sentiment > 0.2
    ).all()
    return alerts

@router.get("/heatmap")
def get_heatmap(db: Session = Depends(get_db)):
    coins = db.query(CoinMetrics).all()
    return [
        {
            "coin":      c.coin,
            "sentiment": c.avg_sentiment,
            "risk":      c.risk_score,
            "signal":    c.signal,
            "mentions":  c.mention_count_day,
        }
        for c in coins
    ]
