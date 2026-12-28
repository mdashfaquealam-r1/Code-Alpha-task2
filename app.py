import streamlit as st
import pandas as pd
import joblib

#loading trained model
model =joblib.load("Sales_prediction_model.pkl")

# App title
st.title("Sales Prediction App")

st.write("Predict sales using advertising budgets.")

# User inputs
st.subheader("Enter Advertising Budget")

tv = st.number_input("TV Advertising Budget", min_value=0.0, value=150.0)

radio = st.number_input("Radio Advertising Budget", min_value=0.0, value=25.0)

newspaper = st.number_input("Newspaper Advertising Budget", min_value=0.0, value=20.0)

# Prediction button
if st.button("Predict Sales"):

    input_data = pd.DataFrame({
        "TV": [tv],
        "Radio": [radio],
        "Newspaper": [newspaper]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Sales: {prediction[0]:.2f}")