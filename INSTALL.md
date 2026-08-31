# Installation

## 1. Prerequisites

- Python 3.11 or later
- `pip` (usually bundled with Python)

## 2. Get the Code

Obtain the project source code (e.g., clone the repository if available, or copy
the files into a local directory).

## 3. Install Dependencies

Create a virtual environment and install the requirements:

```bash
# Create and activate a virtual environment
python -m venv .venv
# On Unix/macOS:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install the package and its dependencies
pip install -r requirements.txt
```

A convenience script `install.sh` may be provided to automate these steps.

## 4. Environment Variables

Copy the template file `.env.example` to `.env` and adjust the values as
desired, or set the variables manually in your shell:

- `PARQUET_PATH` – path to the Parquet dataset (default: `data/dataset.parquet`)
- `PORT` – web server port (default: `8000`)
- `ROWS` – dataset row count (default: `10000`)
- `SEED` – random seed (default: `42`)

Example:

```bash
export PARQUET_PATH=custom_data.parquet
export ROWS=5000
export SEED=123
```

## 5. Run the Development Server

Start the Flask development server with:

```bash
flask --app app run --debug
```

By default the server listens on `http://0.0.0.0:8000` (configurable via the `PORT`
environment variable).

## 6. Troubleshooting

- **Parquet file not found**: Ensure the directory specified by `PARQUET_PATH`
  exists and is writable, or let the application generate the file automatically
  on first request.
- **Memory issues with Dask**: If processing large datasets, consider setting
  `ROWS` to a smaller value or adjusting Dask chunk sizes in the source code.
- **Port already in use**: Change the `PORT` environment variable to a free port.