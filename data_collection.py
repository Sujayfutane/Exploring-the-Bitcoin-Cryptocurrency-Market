# ============================================================
# DATA COLLECTION MODULE
# ============================================================

import pandas as pd
import warnings

from pathlib import Path

from config import DATA_DIR

warnings.filterwarnings("ignore")


def load_crypto_data():

    print("\nLoading Cryptocurrency Datasets...")

    csv_files = list(DATA_DIR.glob("*.csv"))

    if not csv_files:

        raise FileNotFoundError(
            f"No CSV files found inside {DATA_DIR}"
        )

    all_data = []

    for file in csv_files:

        try:

            df = pd.read_csv(file)

            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
                .str.replace(" ", "_")
            )

            # Identify cryptocurrency name

            if "name" in df.columns:

                coin_name = str(
                    df["name"].dropna().iloc[0]
                ) if not df["name"].dropna().empty else file.stem

            else:

                coin_name = (
                    file.stem
                    .replace("coin_", "")
                    .replace("_", " ")
                    .title()
                )

            df["cryptocurrency"] = coin_name

            all_data.append(df)

            print(
                f"Loaded: {coin_name} | "
                f"Records: {len(df)}"
            )

        except Exception as e:

            print(f"Error loading {file.name}: {e}")

    if not all_data:

        raise ValueError(
            "No valid cryptocurrency datasets could be loaded."
        )

    combined_df = pd.concat(
        all_data,
        ignore_index=True
    )

    print("\nAll cryptocurrency datasets loaded successfully.")

    return combined_df