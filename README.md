# Monte Carlo Stock Price Simulator

A Python tool that simulates thousands of possible future price paths for a stock using **Geometric Brownian Motion (GBM)**, calibrated to real historical data. Instead of producing a single price forecast, it models a *range* of plausible outcomes and how likely each one is.

## What it does

1. Pulls historical daily closing prices for a given ticker (via `yfinance`)
2. Calculates the stock's historical **daily drift (μ)** and **daily volatility (σ)** from log returns
3. Simulates thousands of independent future price paths using GBM, starting from the stock's current price
4. Reports summary statistics — mean final price, and a 90% confidence interval (5th–95th percentile) — and visualizes every simulated path as a "fan chart"

## The model

Each simulated path advances one trading day at a time using:

```
S(t+1) = S(t) × exp[(μ − σ²/2) + σ × Z]
```

Where:

- **S(t)** — the simulated stock price on day t
- **μ** — the stock's historical daily drift (average daily log return), estimated from past prices
- **σ** — the stock's historical daily volatility (standard deviation of daily log returns)
- **Z** — a random number drawn fresh from a standard normal distribution for every day, for every simulation — this is what injects randomness into each path

Log returns (rather than simple returns) are used to estimate μ and σ, since GBM assumes log-normally distributed prices and log returns are additive over time — both properties simple returns lack.

## Tech stack

- **yfinance** — historical price data
- **numpy** — vectorized simulation engine (avoids Python-level loops over individual simulations)
- **matplotlib** — fan chart visualization
- **Streamlit** — interactive web interface

## Running it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then set your inputs in the browser:

- **Ticker** — any valid stock symbol (e.g. `NVDA`, `AMD`, `MU`)
- **Period** — how much historical data to use when estimating drift/volatility (e.g. `3y`)
- **Days** — how many trading days ahead to simulate (252 ≈ 1 year)
- **Simulations** — how many independent price paths to generate

Click **Run Simulation** to see the results.

## Project structure

```
monte_carlo.py   # core simulation logic (run_simulation function)
app.py           # Streamlit interface
```

## Example output

For NVDA (3-year lookback, 252-day horizon, 1,000 simulations):

- Mean final price: ~$329
- 90% confidence interval: ~$138 – $663

*(Actual results vary by lookback period and market conditions at time of run.)*

## Notes on interpretation

GBM assumes constant drift and volatility over the simulation horizon, and doesn't account for mean reversion, jumps, or changing market regimes — real prices can and do behave differently, especially in high-volatility names. This model is a tool for reasoning about *uncertainty*, not a prediction of where a stock will actually land.