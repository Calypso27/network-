import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt   

st.title("Network Analysis Dashboard")

st.subheader("Upload your CSV data for network analysis")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("Data Preview:")
    st.write(data)

    st.subheader("Select columns for network analysis")
    all_columns = data.columns.tolist()
    source_col = st.selectbox("Select Source Column", all_columns)
    target_col = st.selectbox("Select Target Column", all_columns)

    if source_col and target_col:
        if st.button("Show Scatter Plot"):
            fig1 = plt.figure(figsize=(10, 6))
            sns.scatterplot(data=data, x=source_col, y=target_col)
            plt.title("Scatter Plot")
            st.pyplot(fig1)
        if st.button("Show Histogram"):
            fig2 = plt.figure(figsize=(10, 6))
            sns.barplot(data=data, x=source_col, y=target_col)
            plt.title("Histogram")
            st.pyplot(fig2)