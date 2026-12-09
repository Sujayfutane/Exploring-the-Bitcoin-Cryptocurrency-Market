# ============================================================
# EXPLORATORY DATA ANALYSIS
# ============================================================

import pandas as pd

from config import REPORT_DIR


def perform_eda(df):

    print("\nStarting Exploratory Data Analysis...")

    report = {}

    report["Total Records"] = len(df)

    report["Total Cryptocurrencies"] = (
        df["cryptocurrency"].nunique()
    )

    report["Start Date"] = str(
        df["date"].min().date()
    )

    report["End Date"] = str(
        df["date"].max().date()
    )

    report["Missing Values"] = int(
        df.isnull().sum().sum()
    )

    report["Duplicate Records"] = int(
        df.duplicated(
            subset=["cryptocurrency", "date"]
        ).sum()
    )

    report["Average Closing Price"] = float(
        df["close"].mean()
    )

    report["Average Trading Volume"] = float(
        df["volume"].mean()
    )

    report["Average Market Capitalization"] = float(
        df["market_cap"].mean()
    )

    print("\n========== EDA REPORT ==========")

    for key, value in report.items():

        print(f"{key}: {value}")

    report_df = pd.DataFrame(

        list(report.items()),

        columns=[
            "Metric",
            "Value"
        ]

    )

    report_df.to_csv(
        REPORT_DIR / "eda_report.csv",
        index=False
    )

    print("\nEDA Report Saved.")

    return report