import streamlit as st
import pandas as pd

st.title("Flight Price Checker")

origin = st.text_input("From", "SIN")
destination = st.text_input("To", "BKK")

if st.button("Search Flights"):

    flights = [
        {"airline": "Scoot", "price": 120, "depart": "08:00"},
        {"airline": "AirAsia", "price": 150, "depart": "12:00"},
        {"airline": "Thai Airways", "price": 210, "depart": "18:00"}
    ]

    df = pd.DataFrame(flights)
    st.dataframe(df)