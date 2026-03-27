from app.database.session import SessionLocal
from app.models.db_models import CoinMetrics, CoinPrice
from datetime import datetime
import random

db = SessionLocal()

COINS = [
    ("DOGE",  0.65,  0.12, 820, 42,  "BUY",  28.5),
    ("SHIB",  0.48,  0.09, 610, 31,  "BUY",  35.2),
    ("PEPE",  0.71,  0.18, 940, 67,  "BUY",  22.1),
    ("FLOKI", 0.22,  0.21, 310, 18,  "HOLD", 48.7),
    ("BONK",  0.55,  0.14, 490, 28,  "BUY",  31.4),
    ("WIF",   0.38,  0.11, 420, 22,  "HOLD", 41.3),
    ("MEME",  -0.15, 0.25, 280, 12,  "HOLD", 55.8),
    ("NEIRO", 0.62,  0.16, 530, 35,  "BUY",  27.9),
    ("POPCAT",0.44,  0.13, 380, 19,  "HOLD", 44.2),
    ("COQ",   -0.32, 0.29, 190,  8,  "SELL", 72.3),
    ("TURBO", 0.58,  0.15, 460, 25,  "BUY",  33.6),
    ("SAMO",  -0.21, 0.22, 240, 10,  "SELL", 68.1),
    ("KISHU", 0.31,  0.10, 320, 16,  "HOLD", 46.5),
    ("ELON",  0.67,  0.19, 710, 48,  "BUY",  24.8),
    ("SAITAMA",0.12, 0.08, 180,  7,  "HOLD", 51.2),
    ("AKITA", -0.28, 0.31, 160,  6,  "SELL", 75.4),
    ("HOGE",  0.42,  0.12, 290, 14,  "HOLD", 43.7),
    ("PIT",   0.53,  0.17, 350, 20,  "BUY",  36.9),
    ("VOLT",  -0.18, 0.24, 210,  9,  "SELL", 63.5),
    ("CATE",  0.35,  0.11, 270, 13,  "HOLD", 47.8),
]

for coin, sent, vol, mentions_day, mentions_hour, signal, risk in COINS:
    # Add metrics
    existing = db.query(CoinMetrics).filter(CoinMetrics.coin == coin).first()
    if existing:
        existing.avg_sentiment        = sent
        existing.sentiment_volatility = vol
        existing.mention_count_day    = mentions_day
        existing.mention_count_hour   = mentions_hour
        existing.signal               = signal
        existing.risk_score           = risk
        existing.updated_at           = datetime.utcnow()
    else:
        db.add(CoinMetrics(
            coin=coin,
            avg_sentiment=sent,
            sentiment_volatility=vol,
            mention_count_day=mentions_day,
            mention_count_hour=mentions_hour,
            signal=signal,
            risk_score=risk,
        ))

    # Add price
    db.add(CoinPrice(
        coin=coin,
        price=round(random.uniform(0.00001, 0.5), 6),
        volume=round(random.uniform(1_000_000, 500_000_000), 2),
        change_pct=round(random.uniform(-15, 25), 2),
    ))

db.commit()
db.close()
print("✅ Mock data inserted successfully!")
