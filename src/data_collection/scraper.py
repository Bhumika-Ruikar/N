"""
Module for scraping tweet data from Twitter/X using ntscraper.
"""
import logging
import random
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
import re

import pandas as pd
from ntscraper import Nitter 
from tqdm import tqdm 

from src.config import HASHTAGS, TWEET_LIMIT_PER_HASHTAG


def _parse_tweet_id_from_link(link: str) -> int:
    """Extracts tweet ID from the tweet link."""
    try:
        return int(link.split('/')[-1].split('#')[0])
    except (ValueError, IndexError):
        # Fallback for unexpected link formats
        return random.randint(10**17, 10**18 - 1)


def _parse_datetime(date_str: str) -> datetime:
    """Parses the date string from ntscraper into a datetime object."""
    # Format: "Nov 21, 2023 · 9:45 AM UTC"
    try:
        # Set timezone to UTC
        dt_obj = datetime.strptime(date_str, '%b %d, %Y · %I:%M %p %Z')
        return dt_obj.replace(tzinfo=datetime.timezone.utc)
    except (ValueError, TypeError):
        # Fallback for different formats or None
        return datetime.now(datetime.timezone.utc)


def scrape_tweets_for_hashtag(hashtag: str, limit: int) -> list[dict]:
    """
    Scrapes tweets for a single hashtag up to a given limit using ntscraper.

    Args:
        hashtag (str): The hashtag to search for (e.g., '#nifty50').
        limit (int): The maximum number of tweets to scrape.

    Returns:
        list[dict]: A list of dictionaries, where each dictionary represents a tweet.
    """
    scraper = Nitter()
    tweets_list = []
    search_term = hashtag.lstrip('#')
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')

    try:
        # ntscraper fetches in pages, so 'number' is an approximate target.
        scraped_data = scraper.get_tweets(
            search_term, mode='hashtag', number=limit, since=yesterday
        )

        for tweet in scraped_data['tweets']:
            content = tweet.get('text', '')

            tweets_list.append({
                "tweet_id": _parse_tweet_id_from_link(tweet.get('link', '')),
                "timestamp": _parse_datetime(tweet.get('date')),
                "username": tweet.get('user', {}).get('username', '').lstrip('@'),
                "content": content,
                "reply_count": tweet.get('stats', {}).get('comments', 0),
                "retweet_count": tweet.get('stats', {}).get('retweets', 0),
                "like_count": tweet.get('stats', {}).get('likes', 0),
                "quote_count": tweet.get('stats', {}).get('quotes', 0),
                "mentioned_users": re.findall(r'@(\w+)', content),
                "hashtags": re.findall(r'#(\w+)', content),
            })
    except Exception as e:
        # ntscraper can sometimes fail if all Nitter instances are down.
        logging.error(f"An error occurred while scraping for {hashtag}: {e}")
    return tweets_list


def run_scraper() -> pd.DataFrame:
    """
    Runs the scraper concurrently for all configured hashtags.

    Returns:
        pd.DataFrame: A DataFrame containing all scraped tweets.
    """
    all_tweets = []
    # Using a lower number of workers as ntscraper can be resource-intensive
    # and might get rate-limited if too many requests are sent at once.
    max_workers = min(len(HASHTAGS), 4)
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        with tqdm(total=len(HASHTAGS), desc="Scraping hashtags") as pbar:
            future_to_hashtag = {
                executor.submit(
                    scrape_tweets_for_hashtag, hashtag, TWEET_LIMIT_PER_HASHTAG
                ): hashtag
                for hashtag in HASHTAGS
            }
            for future in as_completed(future_to_hashtag):
                hashtag = future_to_hashtag[future]
                try:
                    result = future.result()
                    all_tweets.extend(result)
                except Exception as e:
                    logging.error(f"Scraping for {hashtag} generated an exception: {e}")
                pbar.update(1)

    if not all_tweets:
        logging.warning("Scraper returned no tweets. Check network or library status.")
        return pd.DataFrame()

    logging.info(f"Scraped a total of {len(all_tweets)} tweets.")
    return pd.DataFrame(all_tweets)