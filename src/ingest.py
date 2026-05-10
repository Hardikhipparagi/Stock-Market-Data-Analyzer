import yfinance as yf
import sqlite3
import pandas as pd
import datetime as dt


def upsert_daily(ticker="AAPL"):

    df = yf.download(
        ticker,
        start="2023-01-01",
        end=dt.date.today().isoformat()
    )

    df = df.reset_index()

    # Fix tuple column names
    df.columns = [
        col[0].lower() if isinstance(col, tuple)
        else col.lower()
        for col in df.columns
    ]

    conn = sqlite3.connect("db/market.db")

    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
        INSERT INTO candles_daily
        (ticker, date, open, high, low, close, adj_close, volume)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ticker,
            str(row["date"]),
            float(row["open"]),
            float(row["high"]),
            float(row["low"]),
            float(row["close"]),
            float(row["close"]),   # using close instead
            int(row["volume"])
        ))

    conn.commit()

    conn.close()

    print("Stock Data Inserted Successfully")