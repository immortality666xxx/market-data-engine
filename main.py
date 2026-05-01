from data_loader import load_market_data
from analysis import compute_returns, compute_volatility, compute_correlation
import pandas as pd

def main():
    print(">>> Running pipeline")

    tickers = ["SPY", "QQQ", "TLT", "EURUSD=X"]

    # Load data
    prices = load_market_data(tickers)
    print("\nPrices:")
    print(prices.head())
    print("Shape:", prices.shape)

    # Returns
    returns = compute_returns(prices)
    print("\nReturns:")
    print(returns.head())

    # Volatility
    volatility = compute_volatility(returns)
    print("\nVolatility:")
    print(volatility.tail())

    # Correlation
    correlation = compute_correlation(returns)
    print("\nCorrelation:")
    print(correlation)
    
    with pd.ExcelWriter("data/market_analysis.xlsx", engine="openpyxl") as writer:
        prices.to_excel(writer, sheet_name="Prices")
        returns.to_excel(writer, sheet_name="Returns")
        volatility.to_excel(writer, sheet_name="Volatility")
        correlation.to_excel(writer, sheet_name="Correlation")
    
    print("\n>>> Results exported to data/market_analysis.xlsx")

if __name__ == "__main__":
    main()