"""
SchemaAgent — analyses a CSV sample and returns a structured schema description.
Uses pandas for type inference to avoid LLM token cost; LLM is not called.
"""
import pandas as pd
from llm_clients.base_client import BaseLLMClient, LLMResponse


class SchemaAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self.last_response: LLMResponse = LLMResponse(text="", tokens_in=0, tokens_out=0, model="")

    def run(self, csv_sample: str) -> dict:
        import io
        df = pd.read_csv(io.StringIO(csv_sample), dtype=str).fillna("")
        columns = []
        for col in df.columns:
            series = df[col].replace("", pd.NA).dropna()
            inferred_type = self._infer_type(series)
            columns.append({
                "name": col,
                "type": inferred_type,
                "nullable": bool(df[col].eq("").any()),
            })
        return {"columns": columns}

    @staticmethod
    def _infer_type(series: pd.Series) -> str:
        if series.empty:
            return "str"
        # Try integer
        try:
            series.astype(int)
            return "int"
        except (ValueError, TypeError):
            pass
        # Try float
        try:
            series.astype(float)
            return "float"
        except (ValueError, TypeError):
            pass
        # Try date
        sample = str(series.iloc[0])
        if len(sample) >= 8 and any(c in sample for c in ["-", "/"]):
            try:
                pd.to_datetime(series.iloc[:5], errors="raise")
                return "date"
            except Exception:
                pass
        return "str"

    @staticmethod
    def sample_csv(csv_path: str, n_rows: int = 5) -> str:
        df = pd.read_csv(csv_path, dtype=str, nrows=n_rows).fillna("")
        return df.to_csv(index=False)
