import seaborn as sns
import matplotlib.pyplot as plt

def calculate_correlation(returns):

    corr_matrix = returns.corr()

    return corr_matrix


def plot_correlation_matrix(corr_matrix):

    plt.figure(figsize=(8,6))

    sns.heatmap(corr_matrix,
                annot=True,
                cmap="coolwarm",
                center=0)

    plt.title("Stock Correlation Matrix")

    plt.show()