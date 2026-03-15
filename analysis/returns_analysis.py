import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def calculate_daily_returns(data):

    returns = data.pct_change().dropna()

    return returns


def plot_return_distribution(returns):

    plt.figure(figsize=(10,5))

    for column in returns.columns:
        sns.histplot(returns[column], bins=50, kde=True, label=column, alpha=0.5)

    plt.title("Distribution of Daily Returns")
    plt.xlabel("Return")
    plt.legend()

    plt.show()