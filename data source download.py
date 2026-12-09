# ============================================================
# DATA SOURCE DOWNLOAD
# PROJECT: EXPLORING THE BITCOIN CRYPTOCURRENCY MARKET
# ============================================================

import os
import shutil
import kagglehub

from pathlib import Path

# ============================================================
# PROJECT DIRECTORY
# ============================================================

BASE_DIR = Path(
    r"G:\new Practice project\Exploring the Bitcoin Cryptocurrency Market"
)

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# DOWNLOAD DATASET
# ============================================================

print("\nDownloading Cryptocurrency Dataset...")

try:

    dataset_path = kagglehub.dataset_download(
        "sudalairajkumar/cryptocurrencypricehistory"
    )

    print("\nDataset downloaded successfully!")
    print("Downloaded Location:", dataset_path)

    # ========================================================
    # COPY DATASET TO PROJECT DATA DIRECTORY
    # ========================================================

    for root, dirs, files in os.walk(dataset_path):

        for file in files:

            source_file = Path(root) / file

            destination_file = DATA_DIR / file

            shutil.copy2(
                source_file,
                destination_file
            )

            print("Copied:", file)

    print("\n========================================")
    print("DATASET DOWNLOAD COMPLETED SUCCESSFULLY")
    print("========================================")

    print("\nDataset Location:", DATA_DIR)

except Exception as e:

    print("\nDataset Download Failed!")

    print("Error:", e)

    print(
        "\nPlease check your internet connection "
        "and Kaggle access."
    )