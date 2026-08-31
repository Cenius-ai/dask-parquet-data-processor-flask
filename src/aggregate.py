"""Dask-powered aggregation of Parquet data.

Reads the raw Parquet file into a Dask DataFrame and computes
groupby(region, category) aggregations: sum and mean of ``value``.
"""

import dask.dataframe as dd
import pandas as pd


def aggregate(path: str) -> pd.DataFrame:
    """Aggregate raw Parquet data grouped by region + category.

    Args:
        path: Path to the Parquet file produced by ``write_parquet``.

    Returns:
        DataFrame with columns: region, category, sum_value, mean_value,
        sorted by sum_value descending.
    """
    ddf = dd.read_parquet(path, engine="pyarrow")

    # Dask groupby agg with named aggs — compute sum and mean of 'value'
    grouped = ddf.groupby(["region", "category"]).agg(
        sum_value=("value", "sum"),
        mean_value=("value", "mean"),
    )

    result: pd.DataFrame = grouped.compute().reset_index()

    result["sum_value"] = result["sum_value"].round(2)
    result["mean_value"] = result["mean_value"].round(2)

    return result.sort_values("sum_value", ascending=False).reset_index(drop=True)
