import yfinance as yf

def load_market_data(tickers, start_date="2020-01-01"):
    data = yf.download(tickers, start=start_date, auto_adjust=True)

    prices = data["Close"]
    prices = prices.dropna()

    return prices