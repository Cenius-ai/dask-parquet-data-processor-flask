"""Parquet I/O — write and read the raw dataset.

Uses PyArrow for columnar storage with Snappy compression.
"""

import os

import pandas as pd


def write_parquet(df: pd.DataFrame, path: str) -> None:
    """Persist *df* to a local Parquet file.

    Args:
        df: The DataFrame to store.
        path: Destination file path (e.g. ``data/dataset.parquet``).
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    df.to_parquet(path, engine="pyarrow", compression="snappy", index=False)


def read_parquet_pandas(path: str) -> pd.DataFrame:
    """Read a Parquet file into a pandas DataFrame (for validation)."""
    return pd.read_parquet(path, engine="pyarrow")
