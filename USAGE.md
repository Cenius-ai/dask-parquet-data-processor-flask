# Usage

Once installed, the project provides two ways to interact with the data:
a command‑line tool and a web application.

## Command‑Line Interface

After installation via `pip install -r requirements.txt` (or `python setup.py install`),
the console script `dataproc` becomes available. It reads the environment
variables `PARQUET_PATH`, `SEED`, and `ROWS` (with the defaults shown above) to
generate a Parquet dataset if one does not exist, then prints aggregated
statistics to stdout.

```bash
dataproc
```

## Web Application

Start the server:

```bash
flask --app app run --debug
```

The server runs on `http://0.0.0.0:8000` unless overridden by the `PORT` environment
variable.

### Endpoints

**`/`** – Renders an HTML page with an interactive aggregated table.

```bash
curl http://localhost:8000/
```

**`/api/summary`** – Returns the aggregated data as a JSON array of objects.

```bash
curl http://localhost:8000/api/summary
# Example response:
# [
#   { ... fields ... },
#   ...
# ]
```

**`/health`** – Health‑check endpoint.

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

### Customising the Dataset

Set environment variables before starting the server (or before running `dataproc`):

```bash
export ROWS=5000
export SEED=123
export PARQUET_PATH=my_data.parquet
flask --app app run --debug
```

The application generates the Parquet file on first access if it does not
already exist.