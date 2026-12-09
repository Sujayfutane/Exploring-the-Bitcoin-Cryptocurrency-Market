# ============================================================
# PROJECT CONFIGURATION
# EXPLORING THE BITCOIN CRYPTOCURRENCY MARKET
# ============================================================

from pathlib import Path

# Main project directory

BASE_DIR = Path(__file__).resolve().parent

# Data directories

DATA_DIR = BASE_DIR / "data"

OUTPUT_DIR = BASE_DIR / "output"

PROCESSED_DATA_DIR = OUTPUT_DIR / "processed_data"

CHART_DIR = OUTPUT_DIR / "charts"

REPORT_DIR = OUTPUT_DIR / "reports"


# Create directories automatically

for directory in [
    DATA_DIR,
    OUTPUT_DIR,
    PROCESSED_DATA_DIR,
    CHART_DIR,
    REPORT_DIR
]:

    directory.mkdir(parents=True, exist_ok=True)


# Dashboard configuration

PROJECT_TITLE = "Exploring the Bitcoin Cryptocurrency Market"

DASHBOARD_TITLE = "Cryptocurrency Market Intelligence"

DASHBOARD_ICON = "₿"