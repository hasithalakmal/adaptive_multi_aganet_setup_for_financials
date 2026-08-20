import io
import pandas as pd
from .base_reader import BaseReader


class XmlReader(BaseReader):
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        # Try pandas built-in XML parser first; fall back to lxml if needed
        try:
            return pd.read_xml(io.BytesIO(file_bytes))
        except Exception:
            import xml.etree.ElementTree as ET
            root = ET.fromstring(file_bytes.decode("utf-8"))
            records = []
            for child in root:
                record = {sub.tag: sub.text for sub in child}
                if not record:
                    # flat structure where root children are the records
                    record = {child.tag: child.text}
                records.append(record)
            return pd.DataFrame(records)
