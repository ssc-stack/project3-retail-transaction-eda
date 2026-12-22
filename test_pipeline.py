"""Unit tests and data schema validation for Retail Transaction EDA pipeline.

Author: Shashank Singh Chauhan
"""

from pathlib import Path

import pandas as pd
import pytest

from src.eda_pipeline import DATA_PATH, detect_outliers, load_data, summarize_univariate

EXPECTED_COLUMNS = [
    "customer_id",
    "age",
    "gender",
    "city",
    "state",
    "customer_segment",
    "order_id",
    "order_date",
    "product_category",
    "product_subcategory",
    "product_price",
    "quantity",
    "discount_percentage",
    "final_price",
    "payment_method",
    "shipping_type",
    "delivery_days",
    "return_status",
]


@pytest.fixture(scope="module")
def sample_df() -> pd.DataFrame:
    """Small synthetic DataFrame matching the production retail schema."""
    return pd.DataFrame(
        {
            "customer_id": ["C1", "C2", "C3", "C4", "C5", "C6"],
            "age": [25, 34, 42, 29, 51, 38],
            "gender": ["Male", "Female", "Male", "Female", "Male", "Female"],
            "city": ["Delhi", "Mumbai", "Pune", "Jaipur", "Chennai", "Kolkata"],
            "state": [
                "Delhi",
                "Maharashtra",
                "Maharashtra",
                "Rajasthan",
                "Tamil Nadu",
                "West Bengal",
            ],
            "customer_segment": ["New", "Premium", "Regular", "Premium", "Regular", "New"],
            "order_id": ["O1", "O2", "O3", "O4", "O5", "O6"],
            "order_date": pd.to_datetime(
                [
                    "2025-01-01",
                    "2025-01-02",
                    "2025-01-03",
                    "2025-01-04",
                    "2025-01-05",
                    "2025-01-06",
                ]
            ),
            "product_category": [
                "Electronics",
                "Fashion",
                "Health",
                "Beauty",
                "Grocery",
                "Home & Kitchen",
            ],
            "product_subcategory": ["Phone", "Dress", "Protein", "Perfume", "Rice", "Mixer"],
            "product_price": [10000, 2000, 3000, 4000, 5000, 60000],
            "quantity": [1, 2, 1, 2, 1, 4],
            "discount_percentage": [10, 5, 0, 15, 20, 0],
            "final_price": [9000.0, 3800.0, 3000.0, 6800.0, 4000.0, 240000.0],
            "payment_method": [
                "UPI",
                "Credit Card",
                "Debit Card",
                "UPI",
                "Cash on Delivery",
                "Credit Card",
            ],
            "shipping_type": ["Express", "Standard", "Express", "Standard", "Standard", "Express"],
            "delivery_days": [2, 5, 3, 6, 4, 1],
            "return_status": ["No", "Yes", "No", "No", "Yes", "No"],
            "return_encoded": [0, 1, 0, 0, 1, 0],
        }
    )


def test_summarize_univariate_structure(sample_df: pd.DataFrame) -> None:
    """Verify univariate summary returns expected rows, columns, and no nulls."""
    summary = summarize_univariate(sample_df)
    expected_rows = [
        "age",
        "product_price",
        "quantity",
        "discount_percentage",
        "final_price",
        "delivery_days",
    ]
    expected_cols = ["mean", "median", "std", "min", "max", "skewness", "kurtosis"]
    assert list(summary.index) == expected_rows
    assert list(summary.columns) == expected_cols
    assert not summary.isnull().any().any()


def test_detect_outliers_identifies_high_value(sample_df: pd.DataFrame) -> None:
    """Verify IQR outlier detection flags the synthetic extreme final_price value."""
    result = detect_outliers(sample_df, col="final_price")
    for key in ["iqr_upper_fence", "iqr_outliers", "iqr_pct", "z_outliers_gt3", "z_pct"]:
        assert key in result
    assert result["iqr_outliers"] == 1
    assert isinstance(result["iqr_upper_fence"], float)


@pytest.mark.skipif(
    not Path(DATA_PATH).exists(), reason="Raw CSV dataset not present in environment"
)
def test_raw_dataset_schema_and_quality() -> None:
    """Validate row count, required columns, zero nulls in keys, and no duplicates."""
    df = load_data(DATA_PATH)
    assert df.shape[0] == 100_000
    assert all(col in df.columns for col in EXPECTED_COLUMNS)
    for key in ["customer_id", "order_id", "final_price", "product_price"]:
        assert df[key].isnull().sum() == 0
    assert df.duplicated().sum() == 0


@pytest.mark.skipif(
    not Path(DATA_PATH).exists(), reason="Raw CSV dataset not present in environment"
)
def test_raw_dataset_domain_ranges() -> None:
    """Validate business domain constraints on numerical and categorical columns."""
    df = load_data(DATA_PATH)
    assert df["age"].between(18, 65).all()
    assert df["quantity"].ge(1).all()
    assert df["discount_percentage"].between(0, 30).all()
    assert df["final_price"].gt(0).all()
    assert set(df["return_status"].unique()).issubset({"Yes", "No"})
