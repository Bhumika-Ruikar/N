"""
Module for converting textual data into quantitative signals.
"""
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

def generate_tfidf_features(df: pd.DataFrame, max_features: int = 100) -> pd.DataFrame:
    """
    Generates TF-IDF features from cleaned tweet content.

    Args:
        df (pd.DataFrame): DataFrame with 'cleaned_content'.
        max_features (int): The maximum number of features (top terms) to create.

    Returns:
        pd.DataFrame: DataFrame with TF-IDF features appended.
    """
    vectorizer = TfidfVectorizer(max_features=max_features, stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(df['cleaned_content'].fillna(''))
    
    tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=[f"tfidf_{name}" for name in vectorizer.get_feature_names_out()])
    
    # Reset index to ensure proper concatenation
    df.reset_index(drop=True, inplace=True)
    tfidf_df.reset_index(drop=True, inplace=True)

    return pd.concat([df, tfidf_df], axis=1)

def create_composite_signal(df: pd.DataFrame) -> pd.DataFrame:
    """
    Creates a composite trading signal from sentiment and engagement metrics.

    Args:
        df (pd.DataFrame): DataFrame with sentiment and engagement columns.

    Returns:
        pd.DataFrame: DataFrame with the new 'composite_signal' column.
    """
    # Normalize engagement to prevent outliers from dominating
    engagement = df['retweet_count'] + df['like_count'] + df['quote_count']
    log_engagement = np.log1p(engagement) # Use log1p to handle zeros
    
    df['composite_signal'] = df['sentiment_compound'] * log_engagement
    return df