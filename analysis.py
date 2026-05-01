import pandas as pd

def compute_returns(prices):
    """
    Computes daily returns from price data
    """
    returns = prices.pct_change().dropna()
    return returns

def compute_volatility(returns, window=21):
    """
    Computes rolling volatility (standard deviation) of returns
    """
    volatility = returns.rolling(window=window).std()
    return volatility

def compute_correlation(returns):
    """
    Computes correlation matrix of returns
    """
    return returns.corr()


