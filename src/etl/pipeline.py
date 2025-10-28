from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import pandas as pd

from .extract import extract_to_dataframe
from .load import load_dataframe_to_table
from .transform import transform_trips
from .utils.config import AppConfig, get_logger, load_config


logger = get_logger(__name__)


@dataclass
class PipelineResult:
    input_path: str
    output_table: str
    rows_extracted: int
    rows_loaded: int


def run_pipeline(
    input_path: Optional[str] = None,
    output_table: str = "taxi_trips",
    config: Optional[AppConfig] = None,
) -> PipelineResult:
    cfg = config or load_config()
    source = input_path or cfg.default_input_path
    if not source:
        raise ValueError("No input_path provided and INPUT_PATH not set in environment")

    logger.info("Starting ETL: source=%s table=%s", source, output_table)
    raw_df: pd.DataFrame = extract_to_dataframe(source)
    transformed_df: pd.DataFrame = transform_trips(raw_df)
    rows_loaded = load_dataframe_to_table(
        transformed_df[transformed_df.get("is_valid", True) == True],  # noqa: E712
        table_name=output_table,
        database_url=cfg.database_url,
    )
    return PipelineResult(
        input_path=source,
        output_table=output_table,
        rows_extracted=len(raw_df),
        rows_loaded=rows_loaded,
    )


