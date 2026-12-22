"""
Retail Transaction Exploratory Data Analysis Pipeline
Author: Shashank Singh Chauhan
Organization: NextHikes IT Solutions
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "retail_large_dataset.csv"
FIG_DIR = BASE_DIR / "reports" / "figures"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["return_encoded"] = df["return_status"].map({"Yes": 1, "No": 0})
    df["age_group"] = pd.cut(df["age"], bins=[17, 29, 45, 60, 100], labels=["18-29", "30-45", "46-60", "60+"])
    df["discount_bin"] = pd.cut(df["discount_percentage"], bins=[-1, 10, 20, 30], labels=["Low (0-10%)", "Moderate (11-20%)", "High (21-30%)"])
    return df


def summarize_univariate(df: pd.DataFrame) -> pd.DataFrame:
    num_cols = ["age", "product_price", "quantity", "discount_percentage", "final_price", "delivery_days"]
    return pd.DataFrame({
        "mean": df[num_cols].mean(),
        "median": df[num_cols].median(),
        "std": df[num_cols].std(),
        "min": df[num_cols].min(),
        "max": df[num_cols].max(),
        "skewness": df[num_cols].skew(),
        "kurtosis": df[num_cols].kurt(),
    }).round(4)


def detect_outliers(df: pd.DataFrame, col: str = "final_price") -> dict:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    upper = q3 + 1.5 * iqr
    iqr_count = int((df[col] > upper).sum())
    z_count = int((np.abs(stats.zscore(df[col])) > 3).sum())
    return {
        "iqr_upper_fence": round(float(upper), 2),
        "iqr_outliers": iqr_count,
        "iqr_pct": round(iqr_count / len(df) * 100, 2),
        "z_outliers_gt3": z_count,
        "z_pct": round(z_count / len(df) * 100, 2),
    }


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    df = load_data()
    print(f"Dataset shape: {df.shape}")
    print(f"Missing values: {df.isnull().sum().sum()} | Duplicate rows: {df.duplicated().sum()}")
    print("\n=== Univariate Summary ===")
    print(summarize_univariate(df))
    print("\n=== Outlier Detection (final_price) ===")
    print(detect_outliers(df))
    print("\n=== Pearson Correlation with final_price ===")
    cols = ["age", "product_price", "quantity", "discount_percentage", "final_price", "delivery_days", "return_encoded"]
    print(df[cols].corr()["final_price"].sort_values(ascending=False).round(4))


if __name__ == "__main__":
    main()
