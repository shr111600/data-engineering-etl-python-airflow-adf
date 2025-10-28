## Data Engineering ETL: Python + Airflow + Azure Data Factory (ADF)

This portfolio-ready project showcases the same ETL logic orchestrated in three ways:

- Python CLI for local development
- Airflow DAG for on-prem/cloud schedulers
- Azure Data Factory (ADF) pipeline templates for Azure-native orchestration

### What it does

The example pipeline loads a sample CSV of NYC taxi trips, performs basic cleansing and enrichment, then loads it into a relational table (SQLite by default). The same transformation code is reused across all orchestrations.

### Repository layout

```
src/etl/
  extract.py      # read CSV or HTTP into DataFrame
  transform.py    # clean + enrich data
  load.py         # write to SQLite (or other DB via SQLAlchemy URL)
  pipeline.py     # compose extract → transform → load
  utils/config.py # config + env management
dags/
  etl_job_dag.py  # Airflow DAG reusing src/etl code
adf/
  pipeline_etl.json  # ADF pipeline template (Copy + Notebook-style pattern)
  README.md
scripts/
  run_local.py    # run ETL locally
data/
  sample_input.csv
requirements.txt
requirements-airflow.txt
.env.example
```

### Quickstart (local Python)

1) Create a virtualenv and install deps

```bash
python -m venv .venv
./.venv/Scripts/activate  # Windows PowerShell
pip install -r requirements.txt
```

2) Configure env (optional; defaults are sane)

```bash
copy .env.example .env  # Windows
# edit .env to point DB_URL if you want something other than SQLite
```

3) Run the pipeline

```bash
python scripts/run_local.py --input data/sample_input.csv --table taxi_trips
```

The result table will be created in `./local.db` (or whatever `DB_URL` you set).

### Airflow usage (optional)

Airflow on Windows requires WSL or containers. To simply showcase the DAG code, install Airflow in a Linux environment (or WSL) using the constraints file pin.

```bash
pip install -r requirements-airflow.txt
export AIRFLOW_HOME=$(pwd)/.airflow
airflow db init
airflow users create --username admin --firstname Admin --lastname User --role Admin --email admin@example.com --password admin
AIRFLOW__CORE__LOAD_EXAMPLES=False airflow webserver -p 8080 &
airflow scheduler &
```

Then ensure your repo root is on `PYTHONPATH` or packaged; the DAG `dags/etl_job_dag.py` will import `src.etl.pipeline`.

### Azure Data Factory (ADF) templates

The `adf/pipeline_etl.json` is a minimal template showing a parameterized pipeline that conceptually mirrors the steps here. Import it into ADF Studio and wire datasets/linked services to your environment. See `adf/README.md`.

### Configuration

Key environment variables (see `.env.example`):

- `DB_URL`: SQLAlchemy URL for target DB. Default: `sqlite:///local.db`
- `INPUT_PATH`: Default input CSV path when not provided by CLI

You can also pass these via CLI flags in `scripts/run_local.py`.

### Extending for interviews

- Swap `SQLite` with Azure SQL or Postgres by updating `DB_URL`.
- Add data quality checks (Great Expectations) before `load`.
- Partitioned loads by date; incremental merge using database `MERGE`.
- Add unit tests with `pytest` and a temporary SQLite file.

### License

MIT


