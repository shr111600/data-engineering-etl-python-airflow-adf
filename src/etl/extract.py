from __future__ import annotations

import io
from typing import Optional

import pandas as pd
import requests

from .utils.config import get_logger


logger = get_logger(__name__)


def extract_to_dataframe(path_or_url: str, file_type: Optional[str] = None) -> pd.DataFrame:
    """Load CSV or Parquet from local path or HTTP(S) into a DataFrame.

    If file_type is not provided, infer from extension.
    """
    lower = path_or_url.lower()
    inferred = file_type or ("parquet" if lower.endswith(".parquet") else "csv")
    logger.info("Extracting input from %s as %s", path_or_url, inferred)

    if lower.startswith("http://") or lower.startswith("https://"):
        response = requests.get(path_or_url, timeout=60)
        response.raise_for_status()
        if inferred == "parquet":
            return pd.read_parquet(io.BytesIO(response.content))
        return pd.read_csv(io.StringIO(response.text))

    if inferred == "parquet":
        return pd.read_parquet(path_or_url)
    return pd.read_csv(path_or_url)


