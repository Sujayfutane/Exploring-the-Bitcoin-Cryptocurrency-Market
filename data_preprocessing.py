# ============================================================
# DATA PREPROCESSING MODULE
# ============================================================

import pandas as pd
import numpy as np

from data_collection import load_crypto_data

from config import PROCESSED_DATA_DIR


def preprocess_data():

    print("\nStarting Data Preprocessing...")

    df = load_crypto_data()

    # --------------------------------------------------------
    # STANDARDIZE COLUMN NAMES
    # --------------------------------------------------------

    df.columns = [
        str(col).strip().lower().replace(" ", "_")
        for col in df.columns
    ]

    # --------------------------------------------------------
    # HANDLE COLUMN NAMES
    # --------------------------------------------------------

    rename_columns = {

        "marketcap": "market_cap",

        "market_capitalization": "market_cap",

        "coinname": "name",

        "coin_name": "name",

        "sno": "serial_number"

    }

    df.rename(
        columns=rename_columns,
        inplace=True
    )

    # --------------------------------------------------------
    # REQUIRED COLUMNS
    # --------------------------------------------------------

    required_columns = [

        "date",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "market_cap"

    ]

    missing_columns = [

        col for col in required_columns
        if col not in df.columns

    ]

    if missing_columns:

        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # --------------------------------------------------------
    # DATE CONVERSION
    # --------------------------------------------------------

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce",
        utc=True
    ).dt.tz_convert(None)

    # --------------------------------------------------------
    # NUMERICAL CONVERSION
    # --------------------------------------------------------

    numeric_columns = [

        "open",
        "high",
        "low",
        "close",
        "volume",
        "market_cap"

    ]

    for col in numeric_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # --------------------------------------------------------
    # REMOVE INVALID RECORDS
    # --------------------------------------------------------

    df.dropna(
        subset=[
            "date",
            "close",
            "cryptocurrency"
        ],
        inplace=True
    )

    df = df[
        (df["close"] > 0)
    ]

    # --------------------------------------------------------
    # REMOVE DUPLICATES
    # --------------------------------------------------------

    df.drop_duplicates(
        subset=[
            "cryptocurrency",
            "date"
        ],
        keep="last",
        inplace=True
    )

    # --------------------------------------------------------
    # SORT DATA
    # --------------------------------------------------------

    df.sort_values(
        ["cryptocurrency", "date"],
        inplace=True
    )

    # --------------------------------------------------------
    # DAILY RETURNS
    # --------------------------------------------------------

    df["daily_return"] = (

        df.groupby("cryptocurrency")["close"]
        .pct_change() * 100

    )

    # --------------------------------------------------------
    # DAILY PRICE CHANGE
    # --------------------------------------------------------

    df["price_change"] = (

        df.groupby("cryptocurrency")["close"]
        .diff()

    )

    # --------------------------------------------------------
    # PRICE VOLATILITY
    # --------------------------------------------------------

    df["volatility"] = (

        df.groupby("cryptocurrency")["daily_return"]
        .transform(
            lambda x: x.rolling(30, min_periods=2).std()
        )

    )

    # --------------------------------------------------------
    # YEAR AND MONTH
    # --------------------------------------------------------

    df["year"] = df["date"].dt.year

    df["month"] = df["date"].dt.month_name()

    df["year_month"] = df["date"].dt.to_period("M").astype(str)

    # --------------------------------------------------------
    # SAVE PROCESSED DATA
    # --------------------------------------------------------

    output_file = (
        PROCESSED_DATA_DIR / "processed_crypto_data.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    print("\nData Preprocessing Completed.")

    print("Total Records:", len(df))

    print("Total Cryptocurrencies:", df["cryptocurrency"].nunique())

    print("Saved:", output_file)

    return df