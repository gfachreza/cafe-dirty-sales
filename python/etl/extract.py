import pandas as pd

def load_raw_csv(path: str) -> pd.DataFrame:
    """
    Load raw CSV file.
    """
    return pd.read_csv(path)
