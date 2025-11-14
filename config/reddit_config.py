"""
Reddit API Configuration for Sentiment Pipeline
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Reddit API Credentials
# Get these from: https://www.reddit.com/prefs/apps
REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID', 'your_client_id_here')
REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET', 'your_client_secret_here')
REDDIT_USER_AGENT = 'sentiment-pipeline:v1.0 (by /u/your_username)'

# Subreddits to monitor (financial focus)
TARGET_SUBREDDITS = [
    'wallstreetbets',
    'stocks',
    'investing',
    'stockmarket',
    'options'
]

# Data collection settings
POSTS_PER_SUBREDDIT = 100
COLLECTION_INTERVAL_SECONDS = 300
MAX_RETRIES = 3
RETRY_DELAY = 5

# Post filtering
MIN_SCORE = 5
MAX_POST_AGE_HOURS = 24

# Rate limiting
RATE_LIMIT_DELAY = 2

def get_reddit_client():
    """Create and return authenticated Reddit client"""
    import praw
    
    reddit = praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT
    )
    
    return reddit

def test_reddit_connection():
    """Test Reddit API connection"""
    try:
        reddit = get_reddit_client()
        subreddit = reddit.subreddit('wallstreetbets')
        print(f"✓ Reddit API connection successful")
        print(f"  Connected to r/{subreddit.display_name}")
        print(f"  Subscribers: {subreddit.subscribers:,}")
        return True
    except Exception as e:
        print(f"✗ Reddit API connection failed: {e}")
        return False

# Stock ticker extraction patterns
TICKER_PATTERNS = [
    r'\$[A-Z]{1,5}\b',
    r'\b[A-Z]{1,5}\b'
]

# Common words to exclude
EXCLUDED_WORDS = {
    'I', 'A', 'THE', 'AND', 'OR', 'BUT', 'FOR', 'NOR', 'YET', 'SO',
    'AT', 'BY', 'IN', 'OF', 'ON', 'TO', 'UP', 'AS', 'AN', 'BE',
    'IS', 'IT', 'WE', 'DO', 'GO', 'NO', 'IF', 'MY', 'US', 'PM',
    'AM', 'DD', 'WSB', 'YOLO', 'FD', 'CEO', 'CFO', 'IPO', 'ETF',
    'EDIT', 'TLDR', 'TL', 'DR'
}

# Known stock tickers
KNOWN_TICKERS = {
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'META', 'NVDA', 'AMD',
    'GME', 'AMC', 'BB', 'NOK', 'PLTR', 'SPCE', 'NIO', 'BABA',
    'SPY', 'QQQ', 'IWM', 'DIA'
}

if __name__ == "__main__":
    print("Testing Reddit configuration...")
    print(f"Target subreddits: {', '.join(TARGET_SUBREDDITS)}")
    print(f"Collection interval: {COLLECTION_INTERVAL_SECONDS}s")
    print()
    test_reddit_connection()