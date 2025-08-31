"""
Module for handling data storage in Parquet format.
"""
import pandas as pd
import logging
from pathlib import Path

def save_to_parquet(df: pd.DataFrame, path: Path):
    """
    Saves a DataFrame to a Parquet file.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        path (Path): The file path to save to.
    """
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(path, engine='pyarrow', index=False)
        logging.info(f"Successfully saved data to {path}")
    except Exception as e:
        logging.error(f"Failed to save data to {path}: {e}")

def load_from_parquet(path: Path) -> pd.DataFrame | None:
    if not path.exists():
        logging.warning(f"File not found at {path}")
        return None
    return pd.read_parquet(path, engine='pyarrow')