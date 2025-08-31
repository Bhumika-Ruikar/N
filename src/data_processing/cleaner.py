"""
Module for cleaning and normalizing tweet data.
"""
import re
import pandas as pd
import logging

def clean_tweet_content(text: str) -> str:
    """
    Cleans tweet text by removing URLs, mentions, hashtags, and excess punctuation.
    This version is more friendly to multilingual content.

    Args:
        text (str): The raw tweet content.

    Returns:
        str: The cleaned tweet content.
    """
    if not isinstance(text, str):
        return ""
    # Remove URLs
    text = re.sub(r"http\S+|www\S+|https\S+", '', text, flags=re.MULTILINE)
    # Remove user @ references and '#' from the tweet
    text = re.sub(r'\@\w+|\#', '', text)
    # Remove characters that are not letters, numbers, or whitespace.
    # This keeps words in different languages intact.
    text = re.sub(r'[^\w\s]', '', text)
    # Remove digits and extra whitespace
    text = re.sub(r'\d+', '', text)
    text = ' '.join(text.split())
    # Convert to lower case
    text = text.lower().strip()
    return text

def process_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Applies all processing steps to the tweet DataFrame.

    Args:
        df (pd.DataFrame): The raw tweet data.

    Returns:
        pd.DataFrame: The processed and cleaned DataFrame.
    """
    logging.info("Starting data processing...")
    # Deduplicate based on tweet_id
    df.drop_duplicates(subset=["tweet_id"], inplace=True)
    logging.info(f"Removed duplicates, {len(df)} unique tweets remaining.")

    # Clean tweet content
    df["cleaned_content"] = df["content"].apply(clean_tweet_content)
    
    # Convert timestamp to datetime objects
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    
    logging.info("Data processing complete.")
    return df