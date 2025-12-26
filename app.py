import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

# 1. Page Configuration
st.set_page_config(page_title="Stock Dashboard", layout="wide")
st.title("📈 Stock Market Dashboard")

# 2. Sidebar Settings
st.sidebar.header("Search Settings")
popular_stocks = ["ZOMATO.NS", "SWIGGY.NS", "RELIANCE.NS", "TCS.NS", "AAPL", "TSLA"]
selected_ticker = st.sidebar.selectbox("Select a Stock", popular_stocks)
manual_ticker = st.sidebar.text_input("OR Type Ticker (Add .NS for Indian stocks)", value="")

# Use manual ticker if typed, otherwise use dropdown
ticker = manual_ticker.upper() if manual_ticker else selected_ticker

# 3. Fetch Data with the Multi-Index Fix
with st.spinner(f'Fetching data for {ticker}...'):
    # The 'multi_level_index=False' is the critical fix for 2025
    data = yf.download(ticker, period="1mo", interval="1d", multi_level_index=False)

# 4. Display Logic
if not data.empty:
    # Ensure column names are clean (removes potential trailing spaces)
    data.columns = data.columns.str.strip()
    
    st.subheader(f"Live Analysis: {ticker}")
    
    # Create the Candlestick Chart
    fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Price Action"
    )])
    
    # Modern Dark Theme and removing the messy slider
    fig.update_layout(
        xaxis_rangeslider_visible=False, 
        template="plotly_dark",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Data Table Section
    with st.expander("View Historical Data Table"):
        st.write(data.tail(10)) # Show last 10 days
else:
    st.error(f"❌ No data found for '{ticker}'.")
    st.info("Tip: Indian stocks need '.NS' (e.g., ZOMATO.NS). Check your internet connection if the error persists.")

# 5. Footer
st.markdown("---")
st.caption("Data provided by Yahoo Finance API via yfinance library.")