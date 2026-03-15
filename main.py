from utils.data_loader import load_stock_data
from analysis.returns_analysis import calculate_daily_returns, plot_return_distribution
from analysis.volatility_analysis import calculate_volatility, plot_volatility
from analysis.correlation_analysis import calculate_correlation, plot_correlation_matrix

tickers = ["AAPL", "MSFT", "GOOG", "AMZN"]

data = load_stock_data(tickers, "2018-01-01", "2023-01-01")

returns = calculate_daily_returns(data)

print("Daily Returns Sample:")
print(returns.head())

volatility = calculate_volatility(returns)

print("\nVolatility:")
print(volatility)

correlation = calculate_correlation(returns)

print("\nCorrelation Matrix:")
print(correlation)

plot_return_distribution(returns)

plot_volatility(returns)

plot_correlation_matrix(correlation)