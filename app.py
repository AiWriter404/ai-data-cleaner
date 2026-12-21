import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Data Cleaner", layout="wide")

def clean_data(df):
    report = {}
    report["rows_before"] = len(df)
    report["duplicates_removed"] = int(df.duplicated().sum())
    report["missing_before"] = int(df.isnull().sum().sum())

    clean_df = df.copy()
    clean_df = clean_df.drop_duplicates()

    for col in clean_df.select_dtypes(include="object").columns:
        clean_df[col] = clean_df[col].astype(str).str.strip().str.title()
        clean_df[col] = clean_df[col].replace(["Nan", "None", ""], "Unknown")

    for col in clean_df.select_dtypes(include="number").columns:
        clean_df[col] = clean_df[col].fillna(clean_df[col].median())

    report["rows_after"] = len(clean_df)
    report["missing_after"] = int(clean_df.isnull().sum().sum())
    return clean_df, report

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

    st.subheader("Problems Found")
    col1, col2 = st.columns(2)
    col1.metric("Duplicate Rows", int(df.duplicated().sum()))
    col2.metric("Missing Values", int(df.isnull().sum().sum()))

    if st.button("Clean My Data"):
        cleaned, report = clean_data(df)

        st.subheader("Cleaning Report")
        c1, c2, c3 = st.columns(3)
        c1.metric("Rows Before", report["rows_before"])
        c2.metric("Rows After", report["rows_after"])
        c3.metric("Missing After", report["missing_after"])

        st.dataframe(cleaned.head(20))

        csv = cleaned.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download Clean CSV",
            csv,
            "cleaned_data.csv",
            "text/csv"
        )
