# Real-Time Market Intelligence System

This project is a data collection and analysis system for real-time market intelligence, focusing on discussions related to the Indian stock market on Twitter/X.

## Features

- **Data Collection**: Scrapes tweets using hashtags like `#nifty50`, `#sensex`, etc., without requiring a paid API.
- **Concurrent Scraping**: Fetches data for multiple hashtags in parallel for efficiency.
- **Data Processing**: Cleans, normalizes, and deduplicates tweet data.
- **Efficient Storage**: Saves processed data in the columnar Parquet format.
- **Quantitative Analysis**:
  - Performs sentiment analysis on tweet content.
  - Generates a composite signal based on sentiment and engagement.
  - Creates TF-IDF features for further machine learning applications.
- **Visualization**: Generates memory-efficient time-series plots of aggregated market sentiment with confidence intervals.

## Project Structure

```
market-intelligence-system/
├── README.md
├── requirements.txt
├── docs/
│   └── technical_documentation.md
├── output/
└── src/
    ├── analysis/
    ├── config.py
    ├── data_collection/
    ├── data_processing/
    └── main.py
```

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd market-intelligence-system
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## How to Run

Execute the main pipeline script from the root directory of the project:

```bash
python -m src.main
```

The script will:
1. Scrape tweets from the last 24 hours.
2. Process and clean the data.
3. Save the raw data to `output/data/tweets.parquet`.
4. Perform analysis and save the enriched data to `output/data/signals.parquet`.
5. Generate a sentiment plot at `output/plots/sentiment_over_time.png`.

## Sample Output

**Sentiment Over Time Plot:**

!Sentiment Plot
*(This image will be generated when you run the script)*