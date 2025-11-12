import streamlit as st
import pandas as pd
st.write("Hello, *World!* :sunglasses:")

df = pd.read_csv("cars24-car-price.csv")
st.dataframe(df)

