from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from app.database.session import Base

class SocialPost(Base):
    __tablename__ = "social_posts"
    id         = Column(Integer, primary_key=True, index=True)
    coin       = Column(String, index=True)
    source     = Column(String)           # "reddit" or "twitter"
    content    = Column(Text)
    score      = Column(Integer, default=0)
    sentiment  = Column(Float, default=0.0)
    created_at = Column(DateTime, server_default=func.now())

class CoinPrice(Base):
    __tablename__ = "coin_prices"
    id         = Column(Integer, primary_key=True, index=True)
    coin       = Column(String, index=True)
    price      = Column(Float)
    volume     = Column(Float)
    change_pct = Column(Float)
    created_at = Column(DateTime, server_default=func.now())

class CoinMetrics(Base):
    __tablename__ = "coin_metrics"
    id                   = Column(Integer, primary_key=True, index=True)
    coin                 = Column(String, index=True)
    mention_count_day    = Column(Integer, default=0)
    mention_count_hour   = Column(Integer, default=0)
    avg_sentiment        = Column(Float, default=0.0)
    sentiment_volatility = Column(Float, default=0.0)
    risk_score           = Column(Float, default=0.0)
    signal               = Column(String, default="HOLD")
    updated_at           = Column(DateTime, server_default=func.now())
