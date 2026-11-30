# Dask Parquet Data Processor — Flask monitoring dashboard reference implementation

**Dask Parquet Data Processor** is Apache-2.0-licensed and fully open-source: a monitoring dashboard written in Flask that you can run, modify, and ship commercially without restrictions. A self-contained Python tool that generates a seeded realistic sales transaction dataset, writes it to Parquet, processes it with Dask DataFrames using groupby and aggregation (total revenue and units by product_categ…. Grab Dask Parquet Data Processor from this repo and self-host it, or [remix it on cenius.ai](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask) — the platform grants full rebrand rights on every change.


[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE) ![Stack](https://img.shields.io/badge/Stack-Flask-3b82f6) [![Built with cenius.ai](https://img.shields.io/badge/Built%20with-cenius.ai-8b5cf6)](https://cenius.ai)

[![Open in cenius.ai](https://img.shields.io/badge/▶%20Open%20%26%20edit%20in-cenius.ai-8b5cf6?style=for-the-badge)](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask)

> **▶ [Open & edit in cenius.ai](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask)** — one click to an editable workspace: describe changes in plain English, get an instant preview, one-click deploy and host. Modifications made on the platform come with full rebrand & relicense rights.

_Local clone? See [Quick start](#quick-start) below. cenius.ai is the zero-setup path._

## Demo

![Dask Parquet Data Processor demo — monitoring dashboard built with Flask](.github/media/hero.gif)

📽 **[Watch the walkthrough](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask)** — plays on cenius.ai · [MP4 file](.github/media/demo.mp4)

## Screenshots

<img src=".github/media/shot-1.png" width="32%" alt="Dask Parquet Data Processor monitoring dashboard screenshot 1"/> <img src=".github/media/shot-2.png" width="32%" alt="Dask Parquet Data Processor monitoring dashboard screenshot 2"/> <img src=".github/media/shot-3.png" width="32%" alt="Dask Parquet Data Processor monitoring dashboard screenshot 3"/>

## Usage guide

Once installed, the project provides two ways to interact with the data:
a command‑line tool and a web application.

### Command‑Line Interface

After installation via `pip install -r requirements.txt` (or `python setup.py install`),
the console script `dataproc` becomes available. It reads the environment
variables `PARQUET_PATH`, `SEED`, and `ROWS` (with the defaults shown above) to
generate a Parquet dataset if one does not exist, then prints aggregated
statistics to stdout.

```bash
dataproc
```

### Web Application

Start the server:

```bash
flask --app app run --debug
```

The server runs on `http://0.0.0.0:8000` unless overridden by the `PORT` environment
variable.

#### Endpoints

**`/`** – Renders an HTML page with an interactive aggregated table.

```bash
curl http://localhost:8000/
```

**`/api/summary`** – Returns the aggregated data as a JSON array of objects.

```bash
curl http://localhost:8000/api/summary
## Example response:
## [
##   { ... fields ... },
##   ...
## ]
```

**`/health`** – Health‑check endpoint.

```bash
curl http://localhost:8000/health
## {"status":"ok"}
```

#### Customising the Dataset

Set environment variables before starting the server (or before running `dataproc`):

```bash
export ROWS=5000
export SEED=123
export PARQUET_PATH=my_data.parquet
flask --app app run --debug
```

The application generates the Parquet file on first access if it does not
already exist.

_Full guide: [`USAGE.md`](USAGE.md)_

## Features

- Generate realistic sales transactions with fixed seed
- Write dataset to Parquet file
- Compute aggregated summary by product category
- Print aggregated summary to console
- Flask web page showing aggregated table

## Quick start

```bash
./install.sh   # installs dependencies + seeds demo data
```

See [`INSTALL.md`](INSTALL.md) for full setup and usage instructions.

## Architecture

A self-contained Flask project (23 files): top-level directories include `data/`, `dataproc.egg-info/`, `src/`, `static/`, `templates/`, `tests/`. One command (`./install.sh`) covers dependency setup and demo-data seeding. Step-by-step setup guide: [`INSTALL.md`](INSTALL.md).

## FAQ

### What does it take to self-host Dask Parquet Data Processor?

Clone this repository and run `./install.sh`, then start the app as described in [`INSTALL.md`](INSTALL.md). Dask Parquet Data Processor is fully self-hostable — no external services are required to try it.

### Does the Dask Parquet Data Processor license allow commercial use?

Yes. The code is Apache-2.0-licensed — use it, modify it, and ship it commercially. See [LICENSE](LICENSE).

### Which technology stack does Dask Parquet Data Processor use?

Dask Parquet Data Processor is a Flask application — and this repository holds the complete, runnable source, not a stripped-down sample. Highlights include compute aggregated summary by product category.

### Can I change Dask Parquet Data Processor without writing code?

Non-developers can use [cenius.ai](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask) to make changes. Describe your goal in everyday language and the platform delivers an updated, ready-to-run project — zero coding on your part.

### How do I make Dask Parquet Data Processor my own brand?

White-labeling is supported: fork the MIT-licensed source and rebrand it yourself, or use [cenius.ai](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask) to make changes in a guided workspace — platform modifications come with full rebrand rights.

## License & rebranding

Released under the [Apache License 2.0](LICENSE) (© 2026 Cenius AI) — free for personal and commercial use. The Cenius name/logo are trademarks (see NOTICE).

**Need a customized version?** [Remix this app on cenius.ai](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask) — modifications made on the platform come with **full rebrand & relicense rights** over your derivative.

## Built with cenius.ai

This entire application — code, design, seeded demo data — was generated on **[cenius.ai](https://cenius.ai)** from a plain-English description.

- 🚀 [Build your own app on cenius.ai](https://cenius.ai)
- 🎛️ [Remix Dask Parquet Data Processor on the marketplace](https://cenius.ai/marketplace/p/dask-parquet-data-processor?ref=gh&utm_campaign=dask-parquet-data-processor-flask) — open it in a workspace, prompt for changes, and ship your own version.

More open-source apps: [the Cenius-ai catalog](https://github.com/Cenius-ai) · [showcase index](https://github.com/Cenius-ai/showcase)
