import io
import pandas as pd
from .base_reader import BaseReader


class JpegReader(BaseReader):
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        from PIL import Image
        import pytesseract

        image = Image.open(io.BytesIO(file_bytes))
        raw_text = pytesseract.image_to_string(image)
        lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
        if not lines:
            raise ValueError("No text detected in image")

        # Attempt to parse as a table: first non-empty line = headers, rest = rows
        # Use the most common delimiter: tab, then pipe, then multiple spaces
        import re
        delimiter = "\t" if "\t" in lines[0] else "|" if "|" in lines[0] else r"\s{2,}"
        headers = [h.strip() for h in re.split(delimiter, lines[0]) if h.strip()]
        rows = []
        for line in lines[1:]:
            parts = [p.strip() for p in re.split(delimiter, line) if p.strip()]
            if parts:
                # Pad or truncate to match header count
                while len(parts) < len(headers):
                    parts.append("")
                rows.append(parts[: len(headers)])
        return pd.DataFrame(rows, columns=headers)
