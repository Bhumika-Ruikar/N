"""
Module for performing sentiment analysis on tweet content.
"""
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def apply_sentiment_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Applies VADER sentiment analysis to the cleaned tweet content.

    Args:
        df (pd.DataFrame): DataFrame with a 'cleaned_content' column.

    Returns:
        pd.DataFrame: DataFrame with an added 'sentiment_compound' column.
    """
    analyzer = SentimentIntensityAnalyzer()
    
    # VADER is optimized for social media text and works well on un-normalized text.
    # We apply it to the original content for better context.
    df['sentiment_compound'] = df['content'].apply(lambda x: analyzer.polarity_scores(x)['compound'])
    
    return df