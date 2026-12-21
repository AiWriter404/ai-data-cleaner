import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Data Cleaner", layout="wide")

st.title("🧹 AI Data Cleaner")
st.write("Upload your CSV or Excel file and clean it in one click.")

file = st.file_uploader("Upload file", type=["csv", "xlsx"])

if file is not None:
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    st.success(f"File loaded: {file.name}")
    st.write(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
    st.dataframe(df.head(20))
