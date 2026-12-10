from pathlib import Path
import numpy as np
import pandas as pd

TASK = "r"
TARGET = "monthly_savings"
FEATURES = {'income': (20000, 200000, 5), 'fixed_expenses': (5000, 60000, -2), 'discretionary_spend': (1000, 50000, -2), 'dependents': (0, 5, -1)}  # name: (low, high, weight)
PATH = Path(__file__).resolve().parents[1] / "data" / "dataset.csv"


def generate(n=800, seed=44):
    rng = np.random.default_rng(seed)
    df, score = pd.DataFrame(), np.zeros(n)
    for name, (low, high, weight) in FEATURES.items():
        unit = rng.beta(2, 2, n)
        values = low + unit * (high - low)
        whole = isinstance(low, int) and isinstance(high, int)
        df[name] = values.round(0 if whole else 3)
        score += weight * (unit - 0.5)
    score += rng.normal(0, 0.5, n)
    if TASK == "c":
        df[TARGET] = (score > np.median(score)).astype(int)
    else:
        df[TARGET] = (50 + 8 * score).round(2)
    PATH.parent.mkdir(exist_ok=True)
    df.to_csv(PATH, index=False)
    return df
