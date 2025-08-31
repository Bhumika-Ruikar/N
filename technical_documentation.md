# Technical Documentation

## 1. System Architecture

The system is designed as a modular, linear pipeline orchestrated by `src/main.py`. This design promotes separation of concerns and maintainability.

- **`data_collection`**: Responsible for interfacing with Twitter/X. It uses `snscrape` to avoid API limitations. Concurrency is achieved using `ThreadPoolExecutor` to scrape multiple hashtags simultaneously, which is effective for I/O-bound tasks.
- **`data_processing`**: Handles data cleaning, normalization, deduplication, and storage. It uses `pandas` for efficient in-memory manipulation and `pyarrow` to write to Parquet files.
- **`analysis`**: Contains modules for deriving insights. This includes sentiment analysis (`vaderSentiment`), feature engineering (TF-IDF), and signal creation.
- **`config.py`**: Centralizes all constants and configurable parameters, making it easy to adjust the system's behavior without changing code.

## 2. Data Structures and Algorithmic Efficiency

- **Data Collection**: `snscrape` returns a generator, which is memory-efficient as it yields tweets one by one rather than loading all of them into memory at once.
- **Data Processing**: `pandas` DataFrames are used for their optimized, vectorized operations, which are significantly faster than native Python loops for data manipulation.
- **Storage**: **Parquet** was chosen for its columnar storage format. This is highly efficient for analytical queries, as it allows query engines to read only the necessary columns, reducing I/O and improving performance. It also offers excellent compression.
- **Time/Space Complexity**:
  - The scraping process is O(N*M) where N is the number of hashtags and M is the tweet limit per hashtag. Concurrency reduces the wall-clock time but not the total work.
  - Processing and analysis steps are generally O(K), where K is the total number of unique tweets. These operations are highly optimized within `pandas` and `scikit-learn`.
  - Space complexity during processing is O(K) to hold the DataFrame in memory. The use of generators during scraping keeps the initial memory footprint low.

## 3. Problem-Solving and Constraints

- **No Paid API**: The primary constraint was handled by using `snscrape`, a library that scrapes Twitter's frontend. To handle potential anti-bot measures, small random delays are introduced between requests.
- **Unicode Content**: Python 3's native string handling, combined with `pandas` and `pyarrow`'s default UTF-8 encoding, ensures that Unicode characters from Indian languages are handled correctly throughout the pipeline.
- **Memory-Efficient Visualization**: Instead of plotting thousands of individual data points, the `plot_sentiment_over_time` function first resamples the data into hourly aggregates (`mean`, `std`, `count`). This significantly reduces the number of points to plot, making the visualization step fast and low-memory, regardless of the initial dataset size. It also provides a clearer view of the trend and its statistical significance via confidence intervals.

## 4. Scalability (Handling 10x Data)

The current design is suitable for the requested scale but is built with future scalability in mind. To handle 10x (or more) data, the following evolution is recommended:

1.  **Distributed Scraping**: Deploy the scraper script on multiple machines or containers, each with a different IP address or using a rotating proxy service (e.g., AWS PrivateLink, Bright Data) to avoid large-scale IP bans.

2.  **Distributed Processing**: Replace `pandas` with a distributed computing framework like **Dask** or **Apache Spark**.
    - **Dask**: Offers a similar API to pandas, making the transition relatively smooth. It would allow for processing datasets larger than RAM by partitioning DataFrames and executing tasks in parallel across a cluster.
    - **Spark**: A more mature and robust ecosystem for large-scale data processing, ideal for very large datasets (terabytes and beyond).

3.  **Scalable Storage**:
    - Store Parquet files in a distributed object store like **Amazon S3**, **Google Cloud Storage**, or **HDFS**. These systems are built for massive scalability and durability.
    - For real-time signal access, the processed data could be streamed into a time-series database like **InfluxDB** or **TimescaleDB**, which are optimized for fast ingestion and querying of time-stamped data.

4.  **Workflow Orchestration**: For a production environment, the pipeline should be managed by a workflow orchestrator like **Apache Airflow** or **Prefect**. This would handle scheduling, retries, dependency management, and monitoring of the entire ETL process.

By adopting these technologies, the system can scale horizontally to handle a massive increase in data volume and velocity.