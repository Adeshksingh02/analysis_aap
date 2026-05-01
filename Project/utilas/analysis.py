import matplotlib.pyplot as plt
import streamlit as st

def generate_charts(df):
    st.subheader("Data Visualization")

    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    if len(numeric_cols) > 0:
        col = st.selectbox("Select column", numeric_cols)

        fig, ax = plt.subplots()
        df[col].plot(kind='line', ax=ax)
        ax.set_title(f"{col} Trend")

        st.pyplot(fig)
    else:
        st.warning("No numeric columns found")