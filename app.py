import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Data Dashboard")
st.write("Upload a CSV file to get started")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    @st.cache_data
    def load_data(file):
        return pd.read_csv(file)
    
    df = load_data(uploaded_file)
    st.dataframe(df)
    st.subheader("Statistics")
    st.dataframe(df.describe())

    st.subheader("Chart")
    chart_type = st.selectbox("Chart Type", ["bar", "line", "scatter", "pie"])
    x_column = st.selectbox("X Axis", df.columns)
    y_column = st.selectbox("Y Axis", df.select_dtypes(include="number").columns)

    fig, ax = plt.subplots()
    if chart_type == "bar":
        ax.bar(df[x_column], df[y_column])
    elif chart_type == "line":
        ax.plot(df[x_column], df[y_column])
    elif chart_type == "scatter":
        ax.scatter(df[x_column], df[y_column])
    elif chart_type == "pie":
        ax.pie(df[y_column], labels=df[x_column], autopct="%1.1f%%")
    ax.set_xlabel(x_column)
    ax.set_ylabel(y_column)
    st.pyplot(fig)