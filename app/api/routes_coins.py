from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.db_models import CoinMetrics, CoinPrice

router = APIRouter()

@router.get("/coins")
def get_all_coins(db: Session = Depends(get_db)):
    return db.query(CoinMetrics).order_by(
        CoinMetrics.risk_score.desc()
    ).all()

@router.get("/coins/{coin}")
def get_coin_detail(coin: str, db: Session = Depends(get_db)):
    metrics = db.query(CoinMetrics).filter(
        CoinMetrics.coin == coin.upper()
    ).first()
    prices = db.query(CoinPrice).filter(
        CoinPrice.coin == coin.upper()
    ).order_by(CoinPrice.created_at.desc()).limit(48).all()
    return {"metrics": metrics, "price_history": prices}