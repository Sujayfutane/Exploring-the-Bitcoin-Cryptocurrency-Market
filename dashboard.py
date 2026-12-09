# ============================================================
# EXPLORING THE BITCOIN CRYPTOCURRENCY MARKET
# PROFESSIONAL INTERACTIVE STREAMLIT DASHBOARD
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from config import PROCESSED_DATA_DIR


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Crypto Market Intelligence",
    page_icon="₿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PROFESSIONAL DASHBOARD CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
}

h1, h2, h3, h4 {
    color: #FFFFFF;
}

p {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #182943, #243C5A);
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #344C6B;
}

[data-testid="stMetricLabel"] {
    color: #A9BDD8;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background-color: #111C30;
    padding: 10px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    background-color: #243C5A;
    color: white;
    border-radius: 8px;
    padding: 10px 18px;
}

.stTabs [aria-selected="true"] {
    background-color: #0F766E;
}

.section-title {
    font-size: 23px;
    font-weight: bold;
    color: #FFFFFF;
    padding: 15px 0;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}

.stDownloadButton button {
    background-color: #0F766E;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stDownloadButton button:hover {
    background-color: #14B8A6;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# REVISED PROFESSIONAL DASHBOARD HEADER
# NATIVE STREAMLIT COMPONENTS - NO HTML
# ============================================================

with st.container(border=True):

    st.title("₿ Cryptocurrency Market Intelligence")

    st.subheader("Exploring the Bitcoin Cryptocurrency Market")

    st.caption(
        "Historical Price Analysis | Market Capitalization | "
        "Trading Volume | Volatility | Comparative Analytics"
    )

    st.info(
        "An interactive financial analytics platform for exploring "
        "cryptocurrency market performance through historical data "
        "and visualizations."
    )

    header_col1, header_col2, header_col3 = st.columns(3)

    with header_col1:
        st.write("📊 Market Analytics")

    with header_col2:
        st.write("📈 Price Visualization")

    with header_col3:
        st.write("🔍 Comparative Analysis")

st.divider()


# ============================================================
# LOAD PROCESSED DATA
# ============================================================

@st.cache_data
def load_data():

    file_path = (
        PROCESSED_DATA_DIR /
        "processed_crypto_data.csv"
    )

    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    required_columns = [
        "date",
        "cryptocurrency",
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

    # Convert date
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    # Convert numerical columns
    numeric_columns = [
        "open",
        "high",
        "low",
        "close",
        "volume",
        "market_cap",
        "daily_return",
        "volatility"
    ]

    for col in numeric_columns:

        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    # Remove invalid records
    df = df.dropna(
        subset=[
            "date",
            "cryptocurrency",
            "close"
        ]
    )

    # Calculate daily return if missing
    if "daily_return" not in df.columns:

        df["daily_return"] = (
            df.groupby("cryptocurrency")["close"]
            .pct_change() * 100
        )

    # Calculate volatility if missing
    if "volatility" not in df.columns:

        df["volatility"] = (
            df.groupby("cryptocurrency")["daily_return"]
            .rolling(window=7)
            .std()
            .reset_index(level=0, drop=True)
        )

    df = df.sort_values("date")

    return df


try:

    df = load_data()

except FileNotFoundError:

    st.error(
        "Processed cryptocurrency dataset was not found. "
        "Please execute main.py first."
    )

    st.stop()

except Exception as e:

    st.error(f"Error loading dataset: {e}")

    st.stop()


if df.empty:

    st.warning("The processed dataset contains no records.")

    st.stop()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_currency(value):

    if pd.isna(value):
        return "$0"

    if abs(value) >= 1_000_000_000_000:

        return f"${value / 1_000_000_000_000:.2f}T"

    elif abs(value) >= 1_000_000_000:

        return f"${value / 1_000_000_000:.2f}B"

    elif abs(value) >= 1_000_000:

        return f"${value / 1_000_000:.2f}M"

    elif abs(value) >= 1_000:

        return f"${value:,.2f}"

    return f"${value:.4f}"


def create_chart_layout(fig, height=420):

    fig.update_layout(

        template="plotly_dark",

        height=height,

        paper_bgcolor="#111C30",

        plot_bgcolor="#111C30",

        font=dict(
            color="white",
            family="Arial"
        ),

        margin=dict(
            l=35,
            r=35,
            t=65,
            b=40
        ),

        hoverlabel=dict(
            bgcolor="#243C5A",
            font_size=13
        ),

        title_font=dict(
            size=18,
            color="#FFFFFF"
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )

    )

    return fig


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("₿ CRYPTO INTELLIGENCE")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Cryptocurrency Market Analytics Platform"
)

coins = sorted(
    df["cryptocurrency"]
    .dropna()
    .unique()
    .tolist()
)

if not coins:

    st.error("No cryptocurrency names found in the dataset.")

    st.stop()


default_coin_index = (
    coins.index("Bitcoin")
    if "Bitcoin" in coins
    else 0
)

selected_coin = st.sidebar.selectbox(

    "Select Cryptocurrency",

    coins,

    index=default_coin_index

)


# ============================================================
# DATE FILTER
# ============================================================

min_date = df["date"].min().date()

max_date = df["date"].max().date()

date_range = st.sidebar.date_input(

    "Select Analysis Period",

    value=(min_date, max_date),

    min_value=min_date,

    max_value=max_date

)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

    start_date, end_date = date_range

else:

    start_date = min_date

    end_date = max_date


filtered_df = df[

    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)

].copy()


if filtered_df.empty:

    st.warning(
        "No records available for the selected date range."
    )

    st.stop()


coin_df = filtered_df[

    filtered_df["cryptocurrency"] == selected_coin

].sort_values("date")


# ============================================================
# MARKET OVERVIEW METRICS
# ============================================================

latest_data = (

    filtered_df
    .sort_values("date")
    .groupby("cryptocurrency")
    .tail(1)

)

total_coins = filtered_df["cryptocurrency"].nunique()

total_market_cap = latest_data["market_cap"].sum()

total_volume = latest_data["volume"].sum()

bitcoin_data = filtered_df[

    filtered_df["cryptocurrency"]
    .str.lower() == "bitcoin"

]

if not bitcoin_data.empty:

    bitcoin_price = (
        bitcoin_data
        .sort_values("date")["close"]
        .iloc[-1]
    )

else:

    bitcoin_price = 0


st.markdown(
    '<div class="section-title">📊 MARKET OVERVIEW</div>',
    unsafe_allow_html=True
)


c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Cryptocurrencies",
        f"{total_coins:,}"
    )


with c2:

    st.metric(
        "Latest Recorded Market Cap",
        format_currency(total_market_cap)
    )


with c3:

    st.metric(
        "Latest Recorded Volume",
        format_currency(total_volume)
    )


with c4:

    st.metric(
        "Bitcoin Price",
        format_currency(bitcoin_price)
    )


st.markdown("---")


# ============================================================
# DASHBOARD TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(

    [
        "📊 Overview",
        "₿ Bitcoin Analysis",
        "💰 Market Analysis",
        "📈 Price Analysis",
        "⚡ Volatility",
        "🔍 Comparison",
        "📁 Data Explorer"
    ]

)


# ============================================================
# TAB 1: OVERVIEW
# ============================================================

with tab1:

    st.subheader("Cryptocurrency Market Overview")

    col1, col2 = st.columns(2)

    # Market Capitalization

    with col1:

        market_chart = px.bar(

            latest_data.sort_values(
                "market_cap",
                ascending=False
            ).head(10),

            x="cryptocurrency",

            y="market_cap",

            title="Top 10 Cryptocurrencies by Market Capitalization",

            labels={
                "cryptocurrency": "Cryptocurrency",
                "market_cap": "Market Capitalization ($)"
            },

            color="market_cap",

            color_continuous_scale="Blues"

        )

        st.plotly_chart(
            create_chart_layout(market_chart),
            use_container_width=True
        )


    # Market Share

    with col2:

        pie_data = latest_data[
            latest_data["market_cap"] > 0
        ].nlargest(10, "market_cap")

        if not pie_data.empty:

            pie_chart = px.pie(

                pie_data,

                values="market_cap",

                names="cryptocurrency",

                title="Market Capitalization Distribution",

                hole=0.48

            )

            st.plotly_chart(
                create_chart_layout(pie_chart),
                use_container_width=True
            )


    # Overall Market Trend

    st.subheader("Overall Cryptocurrency Market Trends")

    market_trend = (

        filtered_df
        .groupby("date")["market_cap"]
        .sum()
        .reset_index()

    )

    trend_chart = px.area(

        market_trend,

        x="date",

        y="market_cap",

        title="Total Cryptocurrency Market Capitalization Over Time"

    )

    st.plotly_chart(
        create_chart_layout(trend_chart, 480),
        use_container_width=True
    )


# ============================================================
# TAB 2: BITCOIN ANALYSIS
# ============================================================

with tab2:

    st.subheader("Bitcoin Performance Analysis")

    btc = filtered_df[

        filtered_df["cryptocurrency"]
        .str.lower() == "bitcoin"

    ].sort_values("date")


    if btc.empty:

        st.warning("Bitcoin records are unavailable.")

    else:

        btc_latest = btc.iloc[-1]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Latest Recorded Price",
            format_currency(btc_latest["close"])
        )

        col2.metric(
            "Market Capitalization",
            format_currency(btc_latest["market_cap"])
        )

        col3.metric(
            "Trading Volume",
            format_currency(btc_latest["volume"])
        )


        # Bitcoin Price Trend

        btc_chart = px.line(

            btc,

            x="date",

            y="close",

            title="Bitcoin Historical Price Trend",

            labels={
                "date": "Date",
                "close": "Bitcoin Price ($)"
            }

        )

        st.plotly_chart(
            create_chart_layout(btc_chart, 500),
            use_container_width=True
        )


        # Daily Returns

        returns_chart = px.line(

            btc,

            x="date",

            y="daily_return",

            title="Bitcoin Daily Percentage Returns"

        )

        returns_chart.add_hline(
            y=0,
            line_dash="dash"
        )

        st.plotly_chart(
            create_chart_layout(returns_chart),
            use_container_width=True
        )


        # Candlestick Chart

        candle = go.Figure(

            data=[

                go.Candlestick(

                    x=btc["date"],

                    open=btc["open"],

                    high=btc["high"],

                    low=btc["low"],

                    close=btc["close"],

                    name="Bitcoin"

                )

            ]

        )

        candle.update_layout(

            title="Bitcoin OHLC Candlestick Chart",

            xaxis_title="Date",

            yaxis_title="Price ($)"

        )

        st.plotly_chart(
            create_chart_layout(candle, 500),
            use_container_width=True
        )


# ============================================================
# TAB 3: MARKET ANALYSIS
# ============================================================

with tab3:

    st.subheader("Cryptocurrency Market Analysis")

    col1, col2 = st.columns(2)


    with col1:

        market_ranking = latest_data.sort_values(

            "market_cap",
            ascending=False

        ).head(15)

        ranking_chart = px.bar(

            market_ranking,

            x="market_cap",

            y="cryptocurrency",

            orientation="h",

            title="Top 15 Cryptocurrencies",

            color="market_cap",

            color_continuous_scale="Viridis"

        )

        ranking_chart.update_layout(

            yaxis=dict(
                categoryorder="total ascending"
            )

        )

        st.plotly_chart(
            create_chart_layout(ranking_chart),
            use_container_width=True
        )


    with col2:

        volume_chart = px.bar(

            latest_data.nlargest(15, "volume"),

            x="cryptocurrency",

            y="volume",

            title="Top 15 Cryptocurrencies by Trading Volume"

        )

        st.plotly_chart(
            create_chart_layout(volume_chart),
            use_container_width=True
        )


    st.subheader("Cryptocurrency Market Ranking")

    ranking_table = latest_data.sort_values(

        "market_cap",
        ascending=False

    )[

        [
            "cryptocurrency",
            "close",
            "market_cap",
            "volume"
        ]

    ]

    st.dataframe(
        ranking_table,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 4: PRICE ANALYSIS
# ============================================================

with tab4:

    st.subheader(f"{selected_coin} Price Analysis")

    if coin_df.empty:

        st.warning("No data available.")

    else:

        # OHLC Price Trend

        price_chart = px.line(

            coin_df,

            x="date",

            y=["open", "high", "low", "close"],

            title=f"{selected_coin} OHLC Price Trends"

        )

        st.plotly_chart(
            create_chart_layout(price_chart, 500),
            use_container_width=True
        )


        # Trading Volume

        volume_chart = px.area(

            coin_df,

            x="date",

            y="volume",

            title=f"{selected_coin} Trading Volume"

        )

        st.plotly_chart(
            create_chart_layout(volume_chart),
            use_container_width=True
        )


        # Price Distribution

        distribution = px.histogram(

            coin_df,

            x="close",

            nbins=40,

            title="Closing Price Distribution"

        )

        st.plotly_chart(
            create_chart_layout(distribution),
            use_container_width=True
        )


# ============================================================
# TAB 5: VOLATILITY ANALYSIS
# ============================================================

with tab5:

    st.subheader("Cryptocurrency Volatility Analysis")

    volatility_df = (

        filtered_df.groupby("cryptocurrency")

        .agg(

            Average_Return=("daily_return", "mean"),

            Return_Std=("daily_return", "std"),

            Average_Volatility=("volatility", "mean")

        )

        .reset_index()

        .sort_values(
            "Average_Volatility",
            ascending=False
        )

    )

    col1, col2 = st.columns(2)


    with col1:

        volatility_chart = px.bar(

            volatility_df.head(15),

            x="cryptocurrency",

            y="Average_Volatility",

            title="Top 15 Cryptocurrencies by Volatility",

            color="Average_Volatility",

            color_continuous_scale="Reds"

        )

        st.plotly_chart(
            create_chart_layout(volatility_chart),
            use_container_width=True
        )


    with col2:

        return_chart = px.scatter(

            volatility_df,

            x="Average_Return",

            y="Return_Std",

            color="cryptocurrency",

            size="Average_Volatility",

            hover_name="cryptocurrency",

            title="Risk and Return Comparison"

        )

        st.plotly_chart(
            create_chart_layout(return_chart),
            use_container_width=True
        )


    st.info(

        "Volatility measures how widely cryptocurrency returns "
        "fluctuate. Higher volatility indicates larger price "
        "movements, not necessarily higher losses."

    )

    st.dataframe(
        volatility_df,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# TAB 6: COMPARATIVE ANALYSIS
# ============================================================

with tab6:

    st.subheader("Cryptocurrency Comparative Analysis")

    default_comparison = [

        coin for coin in [
            "Bitcoin",
            "Ethereum",
            "Litecoin"
        ]

        if coin in coins

    ][:3]


    comparison_coins = st.multiselect(

        "Select Cryptocurrencies to Compare",

        coins,

        default=default_comparison

    )


    if comparison_coins:

        compare_df = filtered_df[

            filtered_df["cryptocurrency"].isin(
                comparison_coins
            )

        ].copy()


        # Price Comparison

        price_comparison = px.line(

            compare_df,

            x="date",

            y="close",

            color="cryptocurrency",

            title="Cryptocurrency Historical Price Comparison"

        )

        st.plotly_chart(
            create_chart_layout(price_comparison, 500),
            use_container_width=True
        )


        # Normalized Price Performance

        normalized = compare_df.sort_values(
            "date"
        ).copy()

        normalized["indexed_price"] = (

            normalized.groupby("cryptocurrency")["close"]

            .transform(
                lambda x: (
                    x / x.iloc[0] * 100
                    if not x.empty and x.iloc[0] != 0
                    else np.nan
                )
            )

        )

        normalized_chart = px.line(

            normalized,

            x="date",

            y="indexed_price",

            color="cryptocurrency",

            title="Relative Price Performance (Starting Value = 100)"

        )

        st.plotly_chart(
            create_chart_layout(normalized_chart),
            use_container_width=True
        )


        # Correlation Heatmap

        pivot = compare_df.pivot_table(

            index="date",

            columns="cryptocurrency",

            values="daily_return"

        )

        correlation = pivot.corr()

        if len(correlation.columns) > 1:

            heatmap = px.imshow(

                correlation,

                text_auto=".2f",

                color_continuous_scale="RdBu_r",

                zmin=-1,

                zmax=1,

                title="Cryptocurrency Daily Return Correlation"

            )

            st.plotly_chart(
                create_chart_layout(heatmap),
                use_container_width=True
            )

        else:

            st.info(
                "Select at least two cryptocurrencies "
                "to view the correlation heatmap."
            )

    else:

        st.info("Select at least one cryptocurrency.")


# ============================================================
# TAB 7: DATA EXPLORER
# ============================================================

with tab7:

    st.subheader("Cryptocurrency Dataset Explorer")

    st.write(
        "Explore the historical cryptocurrency records "
        "using the available filters."
    )


    default_columns = [

        col for col in [

            "date",
            "cryptocurrency",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "market_cap"

        ]

        if col in filtered_df.columns

    ]


    selected_columns = st.multiselect(

        "Select Columns",

        filtered_df.columns.tolist(),

        default=default_columns

    )


    search_coin = st.text_input(
        "Search Cryptocurrency",
        value=""
    )


    explorer_df = filtered_df.copy()


    if search_coin:

        explorer_df = explorer_df[

            explorer_df["cryptocurrency"].str.contains(

                search_coin,

                case=False,

                na=False

            )

        ]


    if selected_columns:

        explorer_df = explorer_df[selected_columns]


    st.markdown(
        f"**Total Records: {len(explorer_df):,}**"
    )


    st.dataframe(

        explorer_df,

        use_container_width=True,

        hide_index=True

    )


    csv_data = explorer_df.to_csv(
        index=False
    ).encode("utf-8")


    st.download_button(

        label="⬇️ Download Filtered Dataset",

        data=csv_data,

        file_name="cryptocurrency_analysis.csv",

        mime="text/csv"

    )


# ============================================================
# REVISED PROFESSIONAL DASHBOARD FOOTER
# NATIVE STREAMLIT COMPONENTS - NO HTML
# ============================================================

st.divider()

with st.container(border=True):

    st.markdown("### ₿ CRYPTO MARKET INTELLIGENCE")

    st.subheader("Exploring the Bitcoin Cryptocurrency Market")

    st.caption(
        "Interactive Cryptocurrency Data Analytics Platform"
    )

    st.write(
        "Historical Market Analysis | Financial Visualization"
    )

    st.write(
        "Developed using Python, Pandas, NumPy, Plotly and Streamlit."
    )

    st.divider()

    footer_col1, footer_col2, footer_col3 = st.columns(3)

    with footer_col1:
        st.caption("📊 Cryptocurrency Research")

    with footer_col2:
        st.caption("📈 Financial Data Analytics")

    with footer_col3:
        st.caption("🔍 Interactive Visualization")

    st.divider()

    st.caption(
        "Cryptocurrency Market Research | Data Analytics | "
        "Interactive Visualization"
    )
