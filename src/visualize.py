import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("darkgrid")


def plot_stock_data(db="db/market.db", ticker="AAPL"):

    conn = sqlite3.connect(db)

    query = """
    SELECT
        c.date,
        c.close,
        i.sma20,
        i.sma50
    FROM candles_daily c
    JOIN indicators_daily i
    ON c.date = i.date
    WHERE c.ticker=?
    ORDER BY c.date
    """

    df = pd.read_sql_query(query, conn, params=[ticker])

    plt.figure(figsize=(14, 7))

    plt.plot(df["date"], df["close"], label="Close Price")

    plt.plot(df["date"], df["sma20"], label="SMA20")

    plt.plot(df["date"], df["sma50"], label="SMA50")

    plt.title(f"{ticker} Stock Analysis")

    plt.xlabel("Date")

    plt.ylabel("Price")

    plt.legend()

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(f"outputs/{ticker}_analysis.png")

    plt.show()

    print("Chart saved successfully")