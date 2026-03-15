import matplotlib.pyplot as plt

def calculate_volatility(returns):

    volatility = returns.std()

    return volatility


def plot_volatility(returns):

    rolling_vol = returns.rolling(window=30).std()

    plt.figure(figsize=(10,5))

    rolling_vol.plot()

    plt.title("30-Day Rolling Volatility")

    plt.xlabel("Date")
    plt.ylabel("Volatility")

    plt.show()