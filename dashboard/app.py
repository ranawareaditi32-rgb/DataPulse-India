
import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

data_file = BASE_DIR / "data" / "india_population_cleaned.xlsx"

st.set_page_config(
    page_title="DataPulse India",
    page_icon="📊",
    layout="wide"
)

st.title("🇮🇳 DataPulse")
st.subheader("India Public Data Intelligence Platform")

if data_file.exists():

    df = pd.read_excel(data_file)

    st.success("Population dataset loaded successfully!")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Records", len(df))

    with col2:
        st.metric("Total Columns", len(df.columns))

    st.subheader("Population Dataset")
    st.dataframe(df, use_container_width=True)

    st.subheader("Data Summary")
    st.write(df.describe())

else:
    st.error("Dataset not found. Please check your data folder.")
