# Retail Transaction Exploratory Data Analysis (EDA)

![CI](https://github.com/ssc-stack/project3-retail-transaction-eda/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Dataset](https://img.shields.io/badge/Rows-100%2C000-informational)

Comprehensive statistical **Exploratory Data Analysis (EDA)** on a large-scale retail transaction dataset (**100,000 rows × 18 columns**) using univariate, bivariate, and multivariate techniques. Prepared by **Shashank Singh Chauhan** for **NextHikes IT Solutions**.

---

## Project Structure

```text
project3-retail-transaction-eda/
├── .github/
│   └── workflows/
│       └── ci.yml                            # GitHub Actions CI (ruff + pytest)
├── data/
│   └── raw/
│       └── retail_large_dataset.csv          # Raw dataset (100,000 × 18)
├── docs/
│   └── project_brief.pdf                     # Original NextHikes project brief
├── notebooks/                                # Place exploratory Jupyter notebooks here
├── reports/
│   ├── figures/
│   │   ├── 01_univariate_distributions.png   # Histograms & KDE (final_price, product_price)
│   │   ├── 02_outlier_detection.png          # Boxplot IQR & Z-score outlier analysis
│   │   ├── 03_correlation_matrix.png         # Pearson correlation heatmap
│   │   ├── 04_category_performance.png       # Revenue & return rate by category
│   │   └── 05_multivariate_interactions.png  # Category × Discount & Segment × Age heatmaps
│   └── presentation/
│       └── Retail_EDA_NextHikes.pptx         # 8-slide executive presentation
├── src/
│   └── eda_pipeline.py                       # Modular, reproducible Python EDA script
├── tests/
│   └── test_pipeline.py                      # Unit tests & dataset schema validation
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Key Statistical Findings

| Metric | Value |
| :--- | :--- |
| **Total Transactions** | 100,000 (18 columns, 0 missing, 0 duplicates) |
| **Total Revenue** | ₹6.42 Billion |
| **Average Order Value** | ₹64,165.72 (Median: ₹49,752.39) |
| **Return Rate** | 14.81% (14,811 returned orders) |
| **Skewness / Kurtosis (`final_price`)** | +0.935 / +0.169 (right-skewed) |
| **IQR Outliers (`final_price`)** | 1,335 (1.34%, > ₹198,057.68) |
| **Z-Score Outliers (`final_price`, \|Z\| > 3)** | 503 (0.50%) |

- **Correlation Drivers:** `product_price` (`r = +0.731`) and `quantity` (`r = +0.575`) strongly drive `final_price`; `discount_percentage` shows a weak negative correlation (`r = -0.137`). No multicollinearity among independent features.
- **Category Performance:** **Home & Kitchen** leads total revenue (`₹1.09B`, avg `₹64,840/order`); **Health** leads order count (`16,858`).
- **Multivariate Insights:** Low discounts (`0–10%`) generate the highest total revenue across every category; **Premium** customers aged **30–45** record the highest average spend (`₹64,828`).

---

## Visualizations

### 1. Univariate Numerical Distributions
`final_price` is right-skewed (`skewness = +0.935`), while `product_price` is uniformly distributed across ₹500–₹59,998.

![Univariate Distributions](reports/figures/01_univariate_distributions.png)

### 2. Outlier Detection (IQR & Z-Score)
1,335 orders (`1.34%`) fall above the IQR upper fence of ₹198,057.68—retained as genuine high-value bulk purchases.

![Outlier Detection](reports/figures/02_outlier_detection.png)

### 3. Pearson Correlation Matrix
`product_price` (`r = +0.73`) and `quantity` (`r = +0.58`) are the primary drivers of `final_price`, with no multicollinearity among independent variables.

![Pearson Correlation Matrix](reports/figures/03_correlation_matrix.png)

### 4. Category Revenue & Return Rate
Home & Kitchen leads total revenue (`₹1.09B`), while return rates remain tightly clustered around `14.81%` across all categories.

![Category Revenue and Return Rate](reports/figures/04_category_performance.png)

### 5. Multivariate Interactions
Low discounts (`0–10%`) preserve the highest total revenue across every category, and Premium customers aged `30–45` show the highest average spend (`₹64.83K`).

![Multivariate Interactions](reports/figures/05_multivariate_interactions.png)

---

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the EDA pipeline
python src/eda_pipeline.py

# 3. Run unit tests & data validation
pytest -v
```

---

## Author

**Shashank Singh Chauhan**  
- GitHub: [ssc-stack](https://github.com/ssc-stack)  
- LinkedIn: [shashankchauhan-](https://www.linkedin.com/in/shashankchauhan-)