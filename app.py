import pandas as pd
import streamlit as st

st.title("Excel Data Analytics App")

# Read Excel file
df = pd.read_excel("data.xlsx")

# Show data
st.dataframe(df)

# Simple chart
st.line_chart(df.select_dtypes(include="number"))
