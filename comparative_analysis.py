# ============================================================
# COMPARATIVE ANALYSIS
# ============================================================

import pandas as pd


def compare_cryptocurrencies(df):

    print("\nPerforming Comparative Analysis...")

    comparison = (

        df.groupby("cryptocurrency")

        .agg(

            Average_Price=("close", "mean"),

            Maximum_Price=("close", "max"),

            Minimum_Price=("close", "min"),

            Average_Volume=("volume", "mean"),

            Average_Market_Cap=("market_cap", "mean"),

            Average_Daily_Return=("daily_return", "mean")

        )

        .reset_index()

    )

    comparison.sort_values(

        "Average_Market_Cap",

        ascending=False,

        inplace=True

    )

    print("\nCRYPTOCURRENCY COMPARISON")

    print(comparison.to_string(index=False))

    return comparison