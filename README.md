# Stock Market Data Analyzer

A Python-based financial data analysis tool that studies stock market behavior using statistical methods and data visualization.

This project fetches historical stock data and performs quantitative analysis including daily returns, volatility measurement, and correlation analysis between stocks. It provides visual insights into market behavior using multiple charts.

---

## Overview

Financial markets generate time-series data that can reveal patterns about risk, volatility, and relationships between assets.

This project analyzes historical stock prices and produces statistical insights such as:

* Distribution of daily returns
* Rolling volatility trends
* Correlation between different stocks

These analyses help understand market behavior, portfolio diversification, and risk characteristics.

---

## Features

* Fetches historical stock data using Yahoo Finance
* Calculates daily stock returns
* Computes volatility of each stock
* Generates rolling volatility charts
* Analyzes correlation between multiple stocks
* Visualizes return distributions
* Produces correlation heatmaps

---

## Project Structure

```
stock-market-data-analyzer
│
├── analysis
│   ├── returns_analysis.py
│   ├── volatility_analysis.py
│   └── correlation_analysis.py
│
├── utils
│   └── data_loader.py
│
└── main.py
```

* **data_loader.py** – downloads and prepares historical market data
* **returns_analysis.py** – calculates and visualizes daily returns
* **volatility_analysis.py** – computes rolling volatility
* **correlation_analysis.py** – analyzes relationships between stocks
* **main.py** – runs the full analysis pipeline

---

## Key Financial Concepts Used

### Daily Return

Daily return measures the percentage change in price from one day to the next.

Return = (Price_today − Price_yesterday) / Price_yesterday

---

### Volatility

Volatility measures how much a stock’s price fluctuates over time.
It is calculated as the standard deviation of daily returns.

Higher volatility indicates higher risk.

---

### Correlation

Correlation measures how two stocks move relative to each other.

* **+1** → move together
* **0** → no relationship
* **−1** → move opposite

Understanding correlation helps with portfolio diversification.

---

## Example Outputs

The program generates several visualizations:

### Return Distribution

Shows how frequently different return values occur.

### Rolling Volatility

Displays how market risk changes over time using a moving window.

### Correlation Matrix

A heatmap that shows relationships between stocks.

Example correlation output:

```
        AAPL   AMZN   GOOG   MSFT
AAPL    1.00   0.65   0.70   0.77
AMZN    0.65   1.00   0.69   0.72
GOOG    0.70   0.69   1.00   0.80
MSFT    0.77   0.72   0.80   1.00
```

---

## Technologies Used

Python
Pandas
NumPy
Matplotlib
Seaborn
yfinance

---

## How to Run

Install required libraries:

```
pip install pandas numpy matplotlib seaborn yfinance
```

Run the analysis:

```
python main.py
```

The program will:

1. Download historical stock data
2. Calculate daily returns
3. Compute volatility
4. Analyze correlations
5. Generate charts and statistical outputs

---

## Future Improvements

* Portfolio risk analysis
* Additional statistical indicators
* Interactive dashboards using Plotly or Streamlit
* Multi-sector correlation analysis
* Risk-adjusted performance metrics

---

## Author

Rajveer Jaiswal