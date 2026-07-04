import streamlit as st
import matplotlib.pyplot as plt

from monte_carlo import run_simulation

ticker = st.text_input("Enter Stock Ticker", value="NVDA")
days = st.slider("Days", 90, 504, 252)
simulations = st.slider("Simulations", 100, 5000, 1000)
period = st.selectbox("Choose Period", ["6mo", "1y", "2y", "3y", "5y"])

if st.button("Run Simulation"):
    results = run_simulation(ticker, days, simulations, period)
    st.metric(f"Mean Final Price", f"${results['Mean Final Price']:.2f}")
    st.metric(f"95th Percentile", f"${results['95th Percentile']:.2f}")
    st.metric(f"5th Percentile", f"${results['5th Percentile']:.2f}")
    fig, ax = plt.subplots()
    ax.plot(results["Prices"], alpha=0.1)
    ax.set_xlabel("Days")
    ax.set_ylabel("Simulated Prices ($)")
    ax.set_title(f"Monte Carlo Simulation: {ticker} Price Paths ({simulations} simulations, {days} days)")
    st.pyplot(fig)

    




