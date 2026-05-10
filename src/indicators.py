import pandas as pd
import sqlite3

from ta.trend import SMAIndicator, MACD
from ta.momentum import RSIIndicator
from ta.volatility import BollingerBands


def compute_indicators(db="db/market.db", ticker="AAPL"):

    conn = sqlite3.connect(db)

    query = """
    SELECT date, close
    FROM candles_daily
    WHERE ticker=?
    ORDER BY date
    """

    df = pd.read_sql_query(query, conn, params=[ticker])

    close = df["close"]

    sma20 = SMAIndicator(close, window=20).sma_indicator()

    sma50 = SMAIndicator(close, window=50).sma_indicator()

    rsi14 = RSIIndicator(close, window=14).rsi()

    macd_obj = MACD(close)

    macd = macd_obj.macd()

    macd_signal = macd_obj.macd_signal()

    macd_hist = macd_obj.macd_diff()

    bb = BollingerBands(close)

    output = pd.DataFrame({
        "date": df["date"],
        "sma20": sma20,
        "sma50": sma50,
        "rsi14": rsi14,
        "macd": macd,
        "macd_signal": macd_signal,
        "macd_hist": macd_hist,
        "bb_upper": bb.bollinger_hband(),
        "bb_mid": bb.bollinger_mavg(),
        "bb_lower": bb.bollinger_lband()
    })

    output = output.dropna()

    cursor = conn.cursor()

    cursor.executemany(
        """
        INSERT OR REPLACE INTO indicators_daily
        (
        ticker,date,sma20,sma50,rsi14,
        macd,macd_signal,macd_hist,
        bb_upper,bb_mid,bb_lower
        )
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """,
        [(ticker, *row) for row in output.itertuples(index=False, name=None)]
    )

    conn.commit()
    conn.close()

    print("Indicators calculated successfully")