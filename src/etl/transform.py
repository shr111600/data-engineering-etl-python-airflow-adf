from __future__ import annotations

import pandas as pd
from pandas import DataFrame

from .utils.config import get_logger


logger = get_logger(__name__)


def transform_trips(df: DataFrame) -> DataFrame:
    """Clean and enrich taxi trip data.

    Expects columns: pickup_datetime, dropoff_datetime, passenger_count, trip_distance, fare_amount
    Adds: trip_duration_minutes, is_valid, load_timestamp
    """
    df = df.copy()

    # Normalize schema
    rename_map = {
        "tpep_pickup_datetime": "pickup_datetime",
        "tpep_dropoff_datetime": "dropoff_datetime",
    }
    df.rename(columns=rename_map, inplace=True)

    # Parse datetimes
    for col in ["pickup_datetime", "dropoff_datetime"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Types
    for col in ["passenger_count"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ["trip_distance", "fare_amount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Derived metrics
    if {"pickup_datetime", "dropoff_datetime"}.issubset(df.columns):
        duration = (df["dropoff_datetime"] - df["pickup_datetime"]).dt.total_seconds() / 60.0
        df["trip_duration_minutes"] = duration

    # Validity filters
    df["is_valid"] = True
    if "trip_duration_minutes" in df.columns:
        df.loc[df["trip_duration_minutes"].isna() | (df["trip_duration_minutes"] < 0) | (df["trip_duration_minutes"] > 480), "is_valid"] = False
    if "trip_distance" in df.columns:
        df.loc[(df["trip_distance"].isna()) | (df["trip_distance"] < 0) | (df["trip_distance"] > 200), "is_valid"] = False
    if "fare_amount" in df.columns:
        df.loc[(df["fare_amount"].isna()) | (df["fare_amount"] < 0) | (df["fare_amount"] > 1000), "is_valid"] = False

    # Load timestamp
    df["load_timestamp"] = pd.Timestamp.utcnow()

    logger.info("Transformed %d rows (valid=%d)", len(df), int(df["is_valid"].sum()) if "is_valid" in df.columns else len(df))
    return df


