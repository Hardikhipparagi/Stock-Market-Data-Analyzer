import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Market Analyzer")

st.title("📈 Stock Market Data Analyzer")

ticker = st.text_input("Enter Stock Ticker", "AAPL")

conn = sqlite3.connect("db/market.db")

query = """
SELECT date, close
FROM candles_daily
WHERE ticker=?
ORDER BY date
"""

df = pd.read_sql_query(query, conn, params=[ticker])

conn.close()

st.subheader(f"{ticker} Stock Data")

st.dataframe(df.tail())

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(df["date"], df["close"])

ax.set_title(f"{ticker} Closing Price")

ax.set_xlabel("Date")

ax.set_ylabel("Price")

plt.xticks(rotation=45)

st.pyplot(fig)