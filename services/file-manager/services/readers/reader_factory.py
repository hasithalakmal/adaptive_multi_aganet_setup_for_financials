from .base_reader import BaseReader
from .csv_reader import CsvReader
from .xlsx_reader import XlsxReader
from .xls_reader import XlsReader
from .xml_reader import XmlReader
from .pdf_reader import PdfReader
from .jpeg_reader import JpegReader

_REGISTRY: dict[str, BaseReader] = {
    "csv": CsvReader(),
    "xlsx": XlsxReader(),
    "xls": XlsReader(),
    "xml": XmlReader(),
    "pdf": PdfReader(),
    "jpeg": JpegReader(),
    "jpg": JpegReader(),
}


def get_reader(file_type: str) -> BaseReader:
    reader = _REGISTRY.get(file_type.lower())
    if reader is None:
        raise ValueError(f"Unsupported file type: {file_type}")
    return reader
