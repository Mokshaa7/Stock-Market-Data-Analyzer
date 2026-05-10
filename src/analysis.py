import numpy as np

def analyze_stock(df):

    # Daily Returns
    df['Daily Return'] = df['Close'].pct_change()

    # Moving Averages
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['MA50'] = df['Close'].rolling(window=50).mean()

    # Volatility
    volatility = df['Daily Return'].std()

    results = {
        "highest_price": df['High'].max(),
        "lowest_price": df['Low'].min(),
        "average_close": df['Close'].mean(),
        "volatility": volatility
    }

    return results