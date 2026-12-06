# Reproduce and validate this project

Run `python scripts/check_source.py` from the repository root. CI validates Python syntax, XML structure, committed input headers, and R syntax where applicable. These checks do not certify analytical results, fit models, or call paid APIs.

## R dependencies

In R, run:

```r
install.packages(c("ROSE", "caret", "glmnet", "pROC", "randomForest", "tidyverse"))
```

Run the analysis with `Rscript "<script-name>.R"` from any directory. In an interactive R session, set the working directory to the repository root first.

## Data input

Default input: `data/BankChurners.csv` relative to the repository root. Override it with the `BANK_CHURN_DATA` environment variable. Missing inputs stop with an actionable message before analysis. Run `Rscript "Capstone.R"`.

Download the original public BankChurners dataset with `python scripts/setup_data.py`. The source is [Credit Card Customers by Sakshi Goyal](https://www.kaggle.com/datasets/sakshigoyal7/credit-card-customers). Review the dataset terms before using or redistributing it. The downloader validates the CSV headers and writes `data/BankChurners.csv`. Raw data is not committed. If Kaggle requires sign-in, download the same CSV manually and set `BANK_CHURN_DATA`.
