from abc import ABC, abstractmethod
import pandas as pd


class BaseReader(ABC):
    @abstractmethod
    def read(self, file_bytes: bytes, filename: str) -> pd.DataFrame:
        """Read file bytes and return a DataFrame."""
