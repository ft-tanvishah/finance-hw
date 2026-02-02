import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# Simple Page Title
st.title("Finance Dashboard")

# 1. User Inputs
st.sidebar.header("User Input")
ticker_symbol = st.sidebar.text_input("Enter Stock Ticker", "AAPL")

# Date Selection
start_date = st.sidebar.date_input("Start Date", datetime.today() - timedelta(days=365))
end_date = st.sidebar.date_input("End Date", datetime.today())

# 2. Get Data
# We use the yfinance library to get stock info
if ticker_symbol:
    # Make it uppercase just in case
    ticker_symbol = ticker_symbol.upper()
    
    # Get the data
    ticker_data = yf.Ticker(ticker_symbol)
    ticker_df = ticker_data.history(start=start_date, end=end_date)

    # 3. Show Data
    if not ticker_df.empty:
        st.write(f"Shown below are the stock closing prices for **{ticker_symbol}**!")

        # Simple Line Chart
        st.line_chart(ticker_df['Close'])

        # Show key stats
        st.write("### Key Statistics")
        # We can get info from the ticker object
        info = ticker_data.info
        
        # Simple columns for display
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Current Price", info.get('currentPrice', 'N/A'))
            st.metric("Previous Close", info.get('previousClose', 'N/A'))
            
        with col2:
            st.metric("Open Price", info.get('open', 'N/A'))
            st.metric("Volume", info.get('volume', 'N/A'))

        # Show Raw Data at the bottom
        st.write("### Raw Data")
        st.dataframe(ticker_df)
        
    else:
        st.write("No data found. Please check your ticker symbol or date range.")
else:
    st.write("Please enter a stock ticker in the sidebar.")
