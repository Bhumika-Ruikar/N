"""
Configuration settings for the market intelligence system.
"""
from pathlib import Path

# Search parameters
HASHTAGS = ["#nifty50", "#sensex", "#intraday", "#banknifty"]
TWEET_LIMIT_PER_HASHTAG = 1000  # Aim for a total that exceeds the 2000 minimum

# File paths
OUTPUT_DIR = Path("output")
DATA_DIR = OUTPUT_DIR / "data"
PLOT_DIR = OUTPUT_DIR / "plots"

TWEETS_PARQUET_PATH = DATA_DIR / "tweets.parquet"
SIGNALS_PARQUET_PATH = DATA_DIR / "signals.parquet"