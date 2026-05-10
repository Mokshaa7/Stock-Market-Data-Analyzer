import matplotlib.pyplot as plt

def create_visualizations(df):

    # Closing Price Chart
    plt.figure(figsize=(12,6))
    plt.plot(df['Close'])
    plt.title("Closing Price")
    plt.savefig("images/closing_price.png")

    # Moving Average Chart
    plt.figure(figsize=(12,6))
    plt.plot(df['Close'], label='Close')
    plt.plot(df['MA20'], label='MA20')
    plt.plot(df['MA50'], label='MA50')
    plt.legend()
    plt.title("Moving Averages")
    plt.savefig("images/moving_average.png")

    # Return Distribution
    plt.figure(figsize=(10,5))
    df['Daily Return'].hist(bins=50)
    plt.title("Daily Return Distribution")
    plt.savefig("images/returns_distribution.png")