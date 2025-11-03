"""Quick sanity checks for the gender detection dataset.

Usage:
    python -m src.quick_check
"""
from pathlib import Path
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
TRAIN = RAW / "train_data.csv"
TEST  = RAW / "test_data.csv"

def main():
    train = pd.read_csv(TRAIN)
    test  = pd.read_csv(TEST)
    print("Train shape:", train.shape)
    print("Test shape:", test.shape)
    print("Train columns:", train.columns.tolist())
    lowers = [c.lower() for c in train.columns]
    label = None
    for key in ["gender","label","target","class","y"]:
        if key in lowers:
            label = train.columns[lowers.index(key)]
            break
    if label:
        print("Label distribution:")
        print(train[label].value_counts(dropna=False))

if __name__ == "__main__":
    main()