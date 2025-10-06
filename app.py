import streamlit as st
import joblib
import numpy as np


model = joblib.load("model.pkl")


st.title("House Price Prediction APP")

st.divider()

st.write("This app uses machine learning for predicting house price with given features of the house. For using this app you can enter the inpus form this UI and then use predict button")

st.divider()

bedrooms = st.number_input("Number of bedrooms", min_value = 0, value = 0)
bathrooms = st.number_input("Number of bathrooms", min_value = 0, value = 0)
livingarea = st.number_input("Living area", min_value = 0, value = 2000)
condition = st.number_input("Condition", min_value = 0, value = 3)
numberofschools = st.number_input("Number of schools nearby", min_value = 0, value = 0)


st.divider()


predictbutton = st.button("Predict!")






#Order of X ['number of bedrooms', 'number of bathrooms', 'living area', 'condition of the house', 'Number of schools nearby'],