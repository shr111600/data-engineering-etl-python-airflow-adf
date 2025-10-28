from __future__ import annotations

from typing import Literal

import pandas as pd
from sqlalchemy import create_engine, text

from .utils.config import get_logger


logger = get_logger(__name__)


def load_dataframe_to_table(
    df: pd.DataFrame,
    table_name: str,
    database_url: str,
    if_exists: Literal["append", "replace", "fail"] = "append",
) -> int:
    """Write DataFrame to SQL table using SQLAlchemy.

    Returns number of rows written.
    """
    engine = create_engine(database_url)
    with engine.begin() as conn:
        df.to_sql(table_name, con=conn, if_exists=if_exists, index=False)
        # simple row count for verification
        try:
            result = conn.execute(text(f"SELECT COUNT(1) FROM {table_name}"))
            total_rows = int(list(result)[0][0])
            logger.info("Table %s now has %d rows", table_name, total_rows)
        except Exception:  # noqa: BLE001
            total_rows = len(df)
    return len(df)


