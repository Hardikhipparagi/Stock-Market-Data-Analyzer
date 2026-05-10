CREATE TABLE IF NOT EXISTS symbols(
  ticker TEXT PRIMARY KEY,
  name TEXT,
  exchange TEXT,
  currency TEXT
);

CREATE TABLE IF NOT EXISTS candles_daily(
  ticker TEXT,
  date TEXT,
  open REAL,
  high REAL,
  low REAL,
  close REAL,
  adj_close REAL,
  volume INTEGER,
  PRIMARY KEY (ticker, date)
);

CREATE TABLE IF NOT EXISTS indicators_daily(
  ticker TEXT,
  date TEXT,
  sma20 REAL,
  sma50 REAL,
  rsi14 REAL,
  macd REAL,
  macd_signal REAL,
  macd_hist REAL,
  bb_upper REAL,
  bb_mid REAL,
  bb_lower REAL,
  PRIMARY KEY (ticker, date)
);