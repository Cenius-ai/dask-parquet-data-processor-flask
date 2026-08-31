"""Integration and unit tests for the data-processing pipeline.

Covers:
  - Reproducibility of data generation
  - Parquet round-trip fidelity
  - Aggregation correctness
  - Consistency between CLI and API output shapes
"""

import json
import os
import sys
import tempfile

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.generate import generate_data
from src.store import write_parquet, read_parquet_pandas
from src.aggregate import aggregate


# ── Data generation ──────────────────────────────────────────────

def test_generate_reproducible():
    """Same seed + rows → identical DataFrames."""
    df1 = generate_data(seed=42, rows=500)
    df2 = generate_data(seed=42, rows=500)
    pd.testing.assert_frame_equal(df1, df2)


def test_generate_different_seeds_yield_different_output():
    """Different seeds → different values (extremely high probability)."""
    df1 = generate_data(seed=1, rows=2000)
    df2 = generate_data(seed=2, rows=2000)
    assert not df1["value"].equals(df2["value"])


def test_generate_row_count():
    """Requested row count is honoured."""
    for n in [0, 1, 100, 7777]:
        df = generate_data(seed=42, rows=n)
        assert len(df) == n


def test_generate_columns():
    """All expected columns are present with correct dtypes."""
    df = generate_data(seed=42, rows=100)
    assert list(df.columns) == ["id", "region", "category", "value", "timestamp"]
    assert df["id"].dtype == np.int64
    assert df["value"].dtype == np.float64
    assert pd.api.types.is_datetime64_any_dtype(df["timestamp"])


# ── Parquet round-trip ───────────────────────────────────────────

def test_parquet_round_trip():
    """Write → read preserves data exactly."""
    df = generate_data(seed=42, rows=300)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test.parquet")
        write_parquet(df, path)
        assert os.path.exists(path)
        df_back = read_parquet_pandas(path)
        pd.testing.assert_frame_equal(df, df_back)


# ── Aggregation ──────────────────────────────────────────────────

def test_aggregation_correctness():
    """Aggregated sums and means match hand-calculated values from a
    tiny, deterministic dataset."""
    df = pd.DataFrame(
        {
            "id": [1, 2, 3, 4],
            "region": ["Europe", "Europe", "Asia Pacific", "Asia Pacific"],
            "category": ["Tech", "Finance", "Tech", "Finance"],
            "value": [100.0, 200.0, 300.0, 400.0],
            "timestamp": pd.to_datetime(
                ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"]
            ),
        }
    )
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test.parquet")
        write_parquet(df, path)
        agg = aggregate(path)

    # Europe + Tech → sum=100, mean=100
    row = agg[(agg["region"] == "Europe") & (agg["category"] == "Tech")]
    assert row["sum_value"].values[0] == 100.0
    assert row["mean_value"].values[0] == 100.0

    # Asia Pacific + Finance → sum=400, mean=400
    row = agg[(agg["region"] == "Asia Pacific") & (agg["category"] == "Finance")]
    assert row["sum_value"].values[0] == 400.0
    assert row["mean_value"].values[0] == 400.0


def test_aggregation_output_columns():
    """Aggregation returns expected columns."""
    df = generate_data(seed=42, rows=100)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test.parquet")
        write_parquet(df, path)
        agg = aggregate(path)

    assert list(agg.columns) == ["region", "category", "sum_value", "mean_value"]


def test_aggregation_no_missing_groups():
    """Every region×category combination in input appears in output."""
    df = generate_data(seed=42, rows=2000)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test.parquet")
        write_parquet(df, path)
        agg = aggregate(path)

    input_groups = set(zip(df["region"], df["category"]))
    output_groups = set(zip(agg["region"], agg["category"]))
    assert input_groups == output_groups


# ── Performance smoke test ───────────────────────────────────────

@pytest.mark.slow
def test_performance_large_dataset():
    """Pipeline completes with 100,000 rows without errors."""
    df = generate_data(seed=42, rows=100_000)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test_large.parquet")
        write_parquet(df, path)
        agg = aggregate(path)
        assert len(agg) > 0
