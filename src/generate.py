"""Seeded dataset generation.

Produces a reproducible DataFrame with columns:
    id, region, category, value, timestamp

Uses NumPy with a fixed seed and a fixed reference epoch so that
identical (seed, rows) inputs yield identical outputs every run.
"""

from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

# Fixed reference epoch for deterministic timestamps.
_REFERENCE_EPOCH = datetime(2024, 1, 1, tzinfo=timezone.utc)

REGIONS = [
    "North America",
    "Europe",
    "Asia Pacific",
    "Latin America",
    "Middle East & Africa",
]

CATEGORIES = [
    "Technology",
    "Healthcare",
    "Finance",
    "Energy",
    "Consumer Goods",
]


def generate_data(
    seed: int = 42,
    rows: int = 10_000,
) -> pd.DataFrame:
    """Return a DataFrame with *rows* synthetic records.

    Args:
        seed: RNG seed for reproducibility.
        rows: Number of records to generate.

    Returns:
        DataFrame with columns id, region, category, value, timestamp.
    """
    rng = np.random.default_rng(seed)

    ids = np.arange(1, rows + 1, dtype=np.int64)
    region_indices = rng.integers(0, len(REGIONS), size=rows)
    category_indices = rng.integers(0, len(CATEGORIES), size=rows)

    # Value distribution: log-normal to mimic real-world metrics
    #   mean ≈ 500, spread from ~50 to ~5000
    values = np.round(rng.lognormal(mean=6.0, sigma=0.7, size=rows), 2)

    # Timestamps spread across the year 2024
    offsets_minutes = rng.integers(0, 365 * 24 * 60, size=rows)
    timestamps = [
        _REFERENCE_EPOCH + timedelta(minutes=int(m)) for m in offsets_minutes
    ]

    return pd.DataFrame(
        {
            "id": ids,
            "region": [REGIONS[i] for i in region_indices],
            "category": [CATEGORIES[i] for i in category_indices],
            "value": values,
            "timestamp": timestamps,
        }
    )
