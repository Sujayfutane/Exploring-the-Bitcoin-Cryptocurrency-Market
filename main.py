# ============================================================
# MAIN EXECUTION FILE
# EXPLORING THE BITCOIN CRYPTOCURRENCY MARKET
# ============================================================

import warnings

from data_preprocessing import preprocess_data

from exploratory_analysis import perform_eda

from market_analysis import analyze_market

from volatility_analysis import analyze_volatility

from comparative_analysis import compare_cryptocurrencies

from config import REPORT_DIR

warnings.filterwarnings("ignore")


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    print("\n")

    print("=" * 65)

    print("EXPLORING THE BITCOIN CRYPTOCURRENCY MARKET")

    print("=" * 65)

    # --------------------------------------------------------
    # STEP 1: DATA PREPROCESSING
    # --------------------------------------------------------

    print("\n[1/5] DATA PREPROCESSING")

    df = preprocess_data()

    # --------------------------------------------------------
    # STEP 2: EXPLORATORY DATA ANALYSIS
    # --------------------------------------------------------

    print("\n[2/5] EXPLORATORY DATA ANALYSIS")

    eda_report = perform_eda(df)

    # --------------------------------------------------------
    # STEP 3: MARKET ANALYSIS
    # --------------------------------------------------------

    print("\n[3/5] MARKET ANALYSIS")

    market_results = analyze_market(df)

    market_results.to_csv(

        REPORT_DIR / "market_analysis.csv",

        index=False

    )

    # --------------------------------------------------------
    # STEP 4: VOLATILITY ANALYSIS
    # --------------------------------------------------------

    print("\n[4/5] VOLATILITY ANALYSIS")

    volatility_results = analyze_volatility(df)

    volatility_results.to_csv(

        REPORT_DIR / "volatility_analysis.csv",

        index=False

    )

    # --------------------------------------------------------
    # STEP 5: COMPARATIVE ANALYSIS
    # --------------------------------------------------------

    print("\n[5/5] COMPARATIVE ANALYSIS")

    comparison_results = compare_cryptocurrencies(df)

    comparison_results.to_csv(

        REPORT_DIR / "comparative_analysis.csv",

        index=False

    )

    # --------------------------------------------------------
    # COMPLETION
    # --------------------------------------------------------

    print("\n")

    print("=" * 65)

    print("ALL ANALYTICAL OPERATIONS COMPLETED SUCCESSFULLY")

    print("=" * 65)

    print("\nProcessed Dataset:", len(df), "records")

    print("\nGenerated Reports:")

    print("- EDA Report")

    print("- Market Analysis")

    print("- Volatility Analysis")

    print("- Comparative Analysis")

    print("\nTo open the interactive dashboard, execute:")

    print("streamlit run dashboard.py")


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()