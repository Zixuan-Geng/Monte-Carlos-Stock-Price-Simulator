import yfinance as yf
import numpy as np

def run_simulation(ticker, days=252, simulations=1000, period="3y"):
    data = yf.download(ticker, period=period)
    log_returns = np.log(data['Close'] / data['Close'].shift(1)).dropna()
    mu = log_returns.mean().item()
    sigma = log_returns.std().item()
    S0 = data['Close'].iloc[-1].item()

    Z = np.random.standard_normal((days, simulations))
    prices = np.zeros((days, simulations))
    prices[0] = S0

    for t in range(1, days):
        prices[t] = prices[t-1] * np.exp((mu - sigma**2/2) + sigma * Z[t])

    mean_final_price = prices[-1].mean()
    percentile_95 = np.percentile(prices[-1], 95)
    percentile_5 = np.percentile(prices[-1], 5)

    return {"Prices": prices, "Mean Final Price": mean_final_price, "95th Percentile": percentile_95, "5th Percentile": percentile_5}