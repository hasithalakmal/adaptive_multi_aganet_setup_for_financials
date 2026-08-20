import io
import pandas as pd
from .base_reader import BaseReader


class CsvReader(BaseReader):
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        return pd.read_csv(io.BytesIO(file_bytes))
