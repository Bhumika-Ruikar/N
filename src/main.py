"""
Main orchestrator for the market intelligence pipeline.
"""
import logging

from src.data_collection.scraper import run_scraper
from src.data_processing.cleaner import process_data
from src.data_processing.storage import save_to_parquet
from src.analysis.sentiment import apply_sentiment_analysis
from src.analysis.feature_engineering import generate_tfidf_features, create_composite_signal
from src.analysis.visualization import plot_sentiment_over_time
from src.config import TWEETS_PARQUET_PATH, SIGNALS_PARQUET_PATH, PLOT_DIR

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    """Runs the full data collection, processing, and analysis pipeline."""
    
    # 1. Data Collection
    logging.info("--- Starting Data Collection Stage ---")
    raw_tweets_df = run_scraper()
    if raw_tweets_df.empty:
        logging.error("No tweets were scraped. Exiting pipeline.")
        return

    # 2. Data Processing & Storage
    logging.info("\n--- Starting Data Processing Stage ---")
    processed_df = process_data(raw_tweets_df)
    save_to_parquet(processed_df, TWEETS_PARQUET_PATH)

    # 3. Analysis & Insights
    logging.info("\n--- Starting Analysis Stage ---")
    df_with_sentiment = apply_sentiment_analysis(processed_df)
    df_with_signals = create_composite_signal(df_with_sentiment)
    final_df = generate_tfidf_features(df_with_signals)
    save_to_parquet(final_df, SIGNALS_PARQUET_PATH)

    plot_sentiment_over_time(final_df, PLOT_DIR / "sentiment_over_time.png")

if __name__ == "__main__":
    main()