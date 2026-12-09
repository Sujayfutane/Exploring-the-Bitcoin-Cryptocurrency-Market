# ============================================================
# VOLATILITY ANALYSIS
# ============================================================

import pandas as pd
import numpy as np


def analyze_volatility(df):

    print("\nPerforming Volatility Analysis...")

    volatility = (

        df.groupby("cryptocurrency")
        .agg(

            Average_Return=("daily_return", "mean"),

            Return_Std=("daily_return", "std"),

            Maximum_Return=("daily_return", "max"),

            Minimum_Return=("daily_return", "min"),

            Average_Volatility=("volatility", "mean")

        )

        .reset_index()

    )

    volatility["risk_category"] = pd.cut(

        volatility["Average_Volatility"],

        bins=[
            -np.inf,
            2,
            5,
            10,
            np.inf
        ],

        labels=[
            "Low",
            "Moderate",
            "High",
            "Very High"
        ]

    )

    volatility.sort_values(

        "Average_Volatility",

        ascending=False,

        inplace=True

    )

    print("\nCRYPTOCURRENCY VOLATILITY RANKING")

    print(volatility.to_string(index=False))

    return volatility