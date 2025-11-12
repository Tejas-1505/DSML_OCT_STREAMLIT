#import yfinance as yf
import streamlit as st
import pandas as pd

st.header("Stock Market Analysis", divider = 'gray')
#ticker_symbol = "MSFT"
#dat = yf.Ticker(ticker_symbol)
#ticker_df = dat.history(period="1mo")
#st.dataframe(ticker_df)

#st.line_chart(ticker_df.Close)
#st.bar_chart(ticker_df.Volume)
df = pd.read_csv("cars24-car-price.csv")
st.dataframe(df)
st.bar_chart(df, x="seller_type", y="selling_price")