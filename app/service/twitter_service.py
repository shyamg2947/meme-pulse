import tweepy
from app.core.config import TWITTER_BEARER_TOKEN, COINS

client = tweepy.Client(bearer_token="AAAAAAAAAAAAAAAAAAAAALP38QEAAAAA%2FFFPVCG5Mp8%2BwXk%2BuEJ5xz%2BlkK8%3D58pL0T94xeOW4j9xOYcjNNQ9yu0PVtgmFOg0ocoTNftzo9iEyk")

def fetch_twitter_mentions(coin: str, limit: int = 20):
    try:
        query = f"#{coin} OR ${coin} lang:en -is:retweet"
        response = client.search_recent_tweets(
            query=query,
            max_results=min(limit, 100),
            tweet_fields=["text", "created_at"]
        )
        if response.data:
            return [tweet.text for tweet in response.data]
        return []
    except Exception as e:
        print(f"❌ Twitter fetch error for {coin}: {e}")
        return []