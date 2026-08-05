# market_data_client.py

import numpy as np

def get_stock_market_data(symbol: str):
    """
    *** THIS IS A DUMMY IMPLEMENTATION ***

    This function simulates fetching stock market data for a given symbol.
    In a real implementation, this function would call an API like Alpha Vantage
    to get historical stock data.

    For now, it returns a dummy numpy array of historical prices.
    This is to allow for the development of the risk scorer without a real API key.

    Args:
        symbol: The stock symbol of the entity.

    Returns:
        A numpy array of dummy historical prices, or None if the symbol is not "found".
    """
    print(f"INFO: Using dummy stock market data for symbol: {symbol}")

    # Simulate a "not found" case for some symbols
    if symbol is None or "not-found" in symbol:
        return None

    # Return a dummy numpy array of 20 days of prices
    # The prices are generated randomly to simulate daily fluctuations.
    # A real implementation should return actual historical data.
    return np.random.normal(loc=100, scale=5, size=20)
