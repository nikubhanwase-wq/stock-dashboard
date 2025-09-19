# app.py

import streamlit as st
import yfinance as yf
import pandas as pd
import datetime

# Title
st.title("📈 Stock Price Dashboard")

# Sidebar inputs
st.sidebar.header("Stock Selection")
ticker = st.sidebar.text_input("Enter Stock Symbol", "AAPL")

start_date = st.sidebar.date_input("Start Date", datetime.date(2023, 1, 1))
end_date = st.sidebar.date_input("End Date", datetime.date.today())

# Load data
if ticker:
    try:
        data = yf.download(ticker, start=start_date, end=end_date)

        if not data.empty:
            st.subheader(f"Stock Data for {ticker}")
            st.line_chart(data["Close"])
            
            st.subheader("Raw Data")
            st.dataframe(data.tail(10))
        else:
            st.error("No data found for this symbol and date range.")
    except Exception as e:
        st.error(f"Error fetching data: {e}")
