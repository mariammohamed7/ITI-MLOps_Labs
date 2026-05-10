import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """Load dataset from csv file"""
    df = pd.read_csv(path)
    return df