from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "sample_test" / "sample_test_engines.csv"


@st.cache_data
def load_sample_engines() -> pd.DataFrame:
    if not DATA_PATH.exists():
        return pd.DataFrame()
    return pd.read_csv(DATA_PATH)


def feature_columns(df: pd.DataFrame) -> list:
    exclude = {"engine_id", "cycle", "true_rul"}
    return [c for c in df.columns if c not in exclude]