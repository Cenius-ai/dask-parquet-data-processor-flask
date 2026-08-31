"""Flask web application — serves aggregated table + JSON API.

On first request the app ensures the Parquet dataset and aggregations
are ready (idempotent bootstrap).
"""

import os

from flask import Flask, jsonify, render_template

from src.generate import generate_data
from src.store import write_parquet
from src.aggregate import aggregate

DEFAULT_PARQUET_PATH = "data/dataset.parquet"
DEFAULT_SEED = 42
DEFAULT_ROWS = 10_000


def create_app() -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")

    # ── Bootstrap pipeline on first request ──────────────────────
    _ensure_data_ready(app)

    # ── Routes ───────────────────────────────────────────────────
    @app.route("/")
    def index():
        """Serve the main HTML page with the aggregated table."""
        return render_template("index.html")

    @app.route("/api/summary")
    def api_summary():
        """Return aggregated results as JSON."""
        parquet_path = app.config.get("PARQUET_PATH", DEFAULT_PARQUET_PATH)
        agg = aggregate(parquet_path)
        return jsonify(agg.to_dict(orient="records"))

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app


def _ensure_data_ready(app: Flask) -> None:
    """Idempotent bootstrap: generate Parquet + cache aggregated result
    if they don't already exist.
    """
    parquet_path = os.environ.get("PARQUET_PATH", DEFAULT_PARQUET_PATH)
    app.config["PARQUET_PATH"] = parquet_path

    if not os.path.exists(parquet_path):
        seed = int(os.environ.get("SEED", DEFAULT_SEED))
        rows = int(os.environ.get("ROWS", DEFAULT_ROWS))
        app.logger.info(
            "Parquet not found — generating %s rows (seed=%s) …", rows, seed
        )
        df = generate_data(seed=seed, rows=rows)
        write_parquet(df, parquet_path)
        app.logger.info("Parquet written to %s", parquet_path)
    else:
        app.logger.info("Using existing Parquet at %s", parquet_path)


# ── Module-level app for gunicorn / flask run ─────────────────────
app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)
