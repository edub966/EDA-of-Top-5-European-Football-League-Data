import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


DATA_PATH = "../data/raw/Top5_League_Players_2017to2024_dataset.csv"

def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path, sep=";", encoding="latin1", on_bad_lines="skip")

def summarize(df: pd.DataFrame) -> None:
    """Print a basic EDA summary to stdout."""
    print(f"Shape: {df.shape}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nColumn types:\n{df.dtypes.value_counts()}")
    print(f"\nMissing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
    print(f"\nNumeric summary:\n{df.describe()}")

if __name__ == "__main__":
    df = load_data(DATA_PATH)
    summarize(df)

    print(df.columns.tolist())
