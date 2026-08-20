import re
from pathlib import Path
import pandas as pd


def normalize_column(name: str) -> str:
    name = str(name).strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def write_csv(df: pd.DataFrame, output_path: str) -> None:
    df.columns = [normalize_column(c) for c in df.columns]
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
