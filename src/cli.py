"""CLI entry point — generate, store, aggregate, and print a summary table.

Usage:
    dataproc run                  # defaults: seed=42, rows=10_000
    dataproc run --seed 123 --rows 50000
    dataproc run --help
"""

import click

from src.generate import generate_data
from src.store import write_parquet
from src.aggregate import aggregate

DEFAULT_PARQUET_PATH = "data/dataset.parquet"


@click.group()
def main() -> None:
    """Data processing tool — Dask + Parquet pipeline."""


@main.command()
@click.option("--seed", default=42, type=int, help="RNG seed (default: 42).")
@click.option("--rows", default=10_000, type=int, help="Number of rows (default: 10000).")
@click.option(
    "--output",
    default=DEFAULT_PARQUET_PATH,
    type=click.Path(),
    help="Parquet output path.",
)
def run(seed: int, rows: int, output: str) -> None:
    """Generate data, write Parquet, aggregate, and print the summary table."""
    click.echo(f"Generating {rows:,} rows with seed={seed} …")
    df = generate_data(seed=seed, rows=rows)

    click.echo(f"Writing Parquet → {output}")
    write_parquet(df, output)

    click.echo("Aggregating with Dask …")
    agg = aggregate(output)

    click.echo()
    _print_table(agg)


def _print_table(agg) -> None:
    """Pretty-print the aggregated DataFrame to stdout."""
    # Column widths
    headers = ["Region", "Category", "Sum Value", "Mean Value"]
    col_widths = [24, 18, 14, 14]

    # Header
    header_line = "  ".join(h.ljust(w) for h, w in zip(headers, col_widths))
    sep = "─" * len(header_line)
    click.echo(header_line)
    click.echo(sep)

    for _, row in agg.iterrows():
        line = (
            f"{row['region']:<24}  "
            f"{row['category']:<18}  "
            f"{row['sum_value']:>12,.2f}  "
            f"{row['mean_value']:>12,.2f}"
        )
        click.echo(line)

    click.echo(sep)
    click.echo(f"{len(agg)} rows total")


if __name__ == "__main__":
    main()
