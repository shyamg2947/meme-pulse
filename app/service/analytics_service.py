from app.service.twitter_service import fetch_twitter_mentions
from app.service.sentiment_service import analyze_sentiment
from app.database.session import SessionLocal
from app.models.db_models import CoinMetrics
from datetime import datetime

COINS = [
    "DOGE", "SHIB", "PEPE", "FLOKI", "BONK",
    "WIF", "MEME", "NEIRO", "POPCAT", "COQ",
    "TURBO", "SAMO", "KISHU", "ELON", "SAITAMA",
    "AKITA", "HOGE", "PIT", "VOLT", "CATE"
]

def collect_and_analyse():
    db = SessionLocal()
    try:
        for coin in COINS:
            tweets = fetch_twitter_mentions(coin)
            if not tweets:
                continue
            sentiments = [analyze_sentiment(t) for t in tweets]
            avg_sent   = sum(sentiments) / len(sentiments)
            volatility = max(sentiments) - min(sentiments)
            count      = len(tweets)
            signal = "BUY" if avg_sent > 0.2 else "SELL" if avg_sent < -0.2 else "HOLD"
            risk   = round(min(100, (volatility * 50) + (10 if signal == "SELL" else 0)), 1)

            existing = db.query(CoinMetrics).filter(CoinMetrics.coin == coin).first()
            if existing:
                existing.avg_sentiment        = avg_sent
                existing.sentiment_volatility = volatility
                existing.mention_count_day    = count
                existing.mention_count_hour   = count // 24
                existing.signal               = signal
                existing.risk_score           = risk
                existing.updated_at           = datetime.utcnow()
            else:
                db.add(CoinMetrics(
                    coin=coin,
                    avg_sentiment=avg_sent,
                    sentiment_volatility=volatility,
                    mention_count_day=count,
                    mention_count_hour=count // 24,
                    signal=signal,
                    risk_score=risk,
                ))
        db.commit()
        print("✅ Twitter data collected + analytics done")
    except Exception as e:
        print(f"❌ Analytics error: {e}")
    finally:
        db.close()
