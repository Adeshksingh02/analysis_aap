import streamlit as st
import pandas as pd
from utilas.cleaning import clean_data
from utilas.analysis import generate_charts
from utilas.summary import generate_summary
import os

st.title("AI Data Analyzer")

# File Upload
file = st.file_uploader("Upload your dataset (CSV)", type=["csv"])

if file:
    df = pd.read_csv(file, encoding = "latin1")

    st.subheader("Raw Data")
    st.write(df.head())

    # Cleaning
    df = clean_data(df)

    st.subheader("Cleaned Data")
    st.write(df.head())

    # Charts
    generate_charts(df)

    # Insights
    st.subheader("Insights")
    insights = generate_summary(df)

    for ins in insights:
        st.write(ins)

    # Feedback System
    st.subheader("Feedback")

    feedback = st.radio("Was this useful?", ["Yes", "No"])

    if st.button("Submit Feedback"):
        fb_data = pd.DataFrame([[feedback]], columns=["feedback"])

        if os.path.exists("feedback.csv"):
            fb_data.to_csv("feedback.csv", mode='a', header=False, index=False)
        else:
            fb_data.to_csv("feedback.csv", index=False)

        st.success("Feedback saved!")
