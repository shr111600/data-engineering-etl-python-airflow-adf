from __future__ import annotations

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


def _run_etl(**context):  # type: ignore[no-untyped-def]
    # Import inside task for Airflow worker environment
    from src.etl.pipeline import run_pipeline

    input_path = context["params"].get("input_path")
    table_name = context["params"].get("table_name", "taxi_trips")
    result = run_pipeline(input_path=input_path, output_table=table_name)
    return result.__dict__


default_args = {
    "owner": "data-eng",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="etl_job",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    params={
        "input_path": "data/sample_input.csv",
        "table_name": "taxi_trips",
    },
) as dag:
    run_etl = PythonOperator(
        task_id="run_etl",
        python_callable=_run_etl,
        provide_context=True,
    )


