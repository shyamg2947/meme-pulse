from textblob import TextBlob

def analyze_sentiment(text: str) -> float:
    """
    Returns a float between -1.0 and +1.0
    """
    try:
        return TextBlob(text).sentiment.polarity
    except Exception as e:
        print(f"❌ Sentiment error: {e}")
        return 0.0
