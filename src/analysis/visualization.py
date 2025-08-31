"""
Module for creating memory-efficient visualizations.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import logging

def plot_sentiment_over_time(df: pd.DataFrame, output_path: Path):
    """
    Creates and saves a time-series plot of aggregated sentiment.
    This uses resampling to make it memory-efficient for large datasets.

    Args:
        df (pd.DataFrame): DataFrame with 'timestamp' and 'sentiment_compound'.
        output_path (Path): Path to save the plot image.
    """
    logging.info("Generating sentiment over time plot...")
    if df.empty or 'timestamp' not in df.columns or 'sentiment_compound' not in df.columns:
        logging.warning("DataFrame is empty or missing required columns for plotting.")
        return

    df_resampled = df.set_index('timestamp')['sentiment_compound'].resample('H').agg(['mean', 'std', 'size'])
    df_resampled.dropna(inplace=True)

    # Calculate standard error for confidence interval
    df_resampled['sem'] = df_resampled['std'] / (df_resampled['size']**0.5)
    df_resampled['ci_upper'] = df_resampled['mean'] + 1.96 * df_resampled['sem']
    df_resampled['ci_lower'] = df_resampled['mean'] - 1.96 * df_resampled['sem']

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(15, 7))

    ax.plot(df_resampled.index, df_resampled['mean'], label='Hourly Mean Sentiment', color='b')
    ax.fill_between(df_resampled.index, df_resampled['ci_lower'], df_resampled['ci_upper'], color='b', alpha=0.2, label='95% Confidence Interval')

    ax.set_title('Hourly Average Sentiment of Indian Market Tweets', fontsize=16)
    ax.set_xlabel('Time', fontsize=12)
    ax.set_ylabel('Sentiment Compound Score', fontsize=12)
    ax.legend()
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    logging.info(f"Plot saved to {output_path}")
    plt.close(fig)