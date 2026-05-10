from src.ingest import upsert_daily
from src.indicators import compute_indicators
from src.visualize import plot_stock_data
from src.analysis import analyze_returns

ticker = "AAPL"

upsert_daily(ticker=ticker)

compute_indicators(ticker=ticker)

plot_stock_data(ticker=ticker)

analyze_returns(ticker=ticker)