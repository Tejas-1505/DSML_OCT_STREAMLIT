import pandas as pd

import streamlit as st
import pickle

cars_df = pd.read_csv("cars24-car-price.csv")

st.write()

st.dataframe(cars_df.head())

kms= st.number_input("Enter Kms driven")
engine = st.slider("Select engine", 500, 5000, 100)
transmission_type = st.selectbox("transmission_type", ['Manual', 'Automatic'])
fuel_type = st.selectbox("fuel_type", ['Diesel', 'Petrol', 'CNG', 'PNG', 'Electric'])

encode_dict = {'fuel_type': {'Diesel': 1, 'Petrol': 2, 'CNG': 3, 'PNG': 4, 'Electric': 5},
               'transmission_type': {'Manual': 1, 'Automatic': 2}}

fuel_type_encoded = encode_dict['fuel_type'][fuel_type]
transmission_type_encoded = encode_dict['transmission_type'][transmission_type]

def model_predict(kms, fuel_type_encoded, transmission_type_encoded, engine):
    with open('car_pred', 'rb') as file:
        reg_model = pickle.load(file)
        input_features =[[2010.0, 1, kms, fuel_type_encoded, transmission_type_encoded, 19.76, engine, 86.30, 4]]
        return reg_model.predict(input_features)

if st.button("Predict"):
    price = model_predict(kms, fuel_type_encoded, transmission_type_encoded, engine)
    st.text("Price of the car is" + str(price))
##else:
    #st.write("Goodbye")