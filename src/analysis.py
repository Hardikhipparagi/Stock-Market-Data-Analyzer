import sqlite3
import pandas as pd


def analyze_returns(db="db/market.db", ticker="AAPL"):

    conn = sqlite3.connect(db)

    query = """
    SELECT date, close
    FROM candles_daily
    WHERE ticker=?
    ORDER BY date
    """

    df = pd.read_sql_query(query, conn, params=[ticker])

    df["daily_return"] = df["close"].pct_change()

    volatility = df["daily_return"].std()

    avg_return = df["daily_return"].mean()

    highest_price = df["close"].max()

    lowest_price = df["close"].min()

    report = f"""
Stock Analysis Report
=====================

Ticker: {ticker}

Average Daily Return: {avg_return:.4f}

Volatility: {volatility:.4f}

Highest Price: {highest_price:.2f}

Lowest Price: {lowest_price:.2f}
"""

    with open(f"reports/{ticker}_report.txt", "w") as f:
        f.write(report)

    print(report)

    print("Report generated successfully")