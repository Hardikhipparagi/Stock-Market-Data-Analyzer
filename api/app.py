from fastapi import FastAPI
import sqlite3

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Stock Market Data Analyzer API Running"}


@app.get("/stocks/{ticker}")
def get_stock(ticker: str):

    conn = sqlite3.connect("db/market.db")

    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        """
        SELECT *
        FROM candles_daily
        WHERE ticker=?
        ORDER BY date DESC
        LIMIT 10
        """,
        (ticker,)
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]