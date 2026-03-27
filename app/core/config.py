import os
from dotenv import load_dotenv

load_dotenv()

TWITTER_BEARER_TOKEN = os.getenv("AAAAAAAAAAAAAAAAAAAAALP38QEAAAAA%2FFFPVCG5Mp8%2BwXk%2BuEJ5xz%2BlkK8%3D58pL0T94xeOW4j9xOYcjNNQ9yu0PVtgmFOg0ocoTNftzo9iEyk")
DATABASE_URL         = os.getenv("DATABASE_URL", "sqlite:///./memepulse.db")

COINS = [
    "DOGE", "SHIB", "PEPE", "FLOKI", "BONK",
    "WIF", "MEME", "NEIRO", "POPCAT", "COQ",
    "TURBO", "SAMO", "KISHU", "ELON", "SAITAMA",
    "AKITA", "HOGE", "PIT", "VOLT", "CATE"
]
