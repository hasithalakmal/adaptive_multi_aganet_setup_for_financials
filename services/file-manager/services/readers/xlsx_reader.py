import io
import pandas as pd
from .base_reader import BaseReader


class XlsxReader(BaseReader):
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        return pd.read_excel(io.BytesIO(file_bytes), engine="openpyxl")
