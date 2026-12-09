# ============================================================
# CRYPTOCURRENCY MARKET ANALYSIS
# ============================================================

import pandas as pd


def analyze_market(df):

    print("\nPerforming Market Analysis...")

    latest_data = (

        df.sort_values("date")
        .groupby("cryptocurrency")
        .tail(1)

    )

    market_ranking = latest_data[

        [
            "cryptocurrency",
            "close",
            "volume",
            "market_cap"

        ]

    ].sort_values(

        "market_cap",
        ascending=False

    )

    market_ranking["market_share"] = (

        market_ranking["market_cap"] /
        market_ranking["market_cap"].sum()

    ) * 100

    print("\nTOP 10 CRYPTOCURRENCIES")

    print(
        market_ranking.head(10).to_string(index=False)
    )

    return market_ranking