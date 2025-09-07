import streamlit as st
import pandas as pd
import json
from io import StringIO, BytesIO

def json_to_dataframe(file):
    try:
        data = json.load(file)
        df = pd.DataFrame(data)
        return df
    except Exception as e:
        st.error(f"Error reading JSON file: {e}")
        return None

def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8')

# Streamlit UI
st.title("JSON to DataFrame Converter")

uploaded_file = st.file_uploader("Upload your JSON file", type=["json"])

if uploaded_file is not None:
    df = json_to_dataframe(uploaded_file)

    if df is not None:
        st.subheader("Top 10 Rows of the DataFrame:")
        st.dataframe(df.head(10))

        csv_data = convert_df_to_csv(df)
        
        st.download_button(
            label="Download Data as CSV",
            data=csv_data,
            file_name='converted_data.csv',
            mime='text/csv'
        )
