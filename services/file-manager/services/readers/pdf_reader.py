import io
import pandas as pd
from .base_reader import BaseReader


class PdfReader(BaseReader):
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        import pdfplumber
        all_rows = []
        headers = None
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                tables = page.extract_tables()
                for table in tables:
                    if not table:
                        continue
                    if headers is None:
                        headers = [str(h).strip() if h else f"col_{i}" for i, h in enumerate(table[0])]
                        for row in table[1:]:
                            all_rows.append(row)
                    else:
                        for row in table:
                            all_rows.append(row)
        if not headers:
            raise ValueError("No tables found in PDF")
        return pd.DataFrame(all_rows, columns=headers)
