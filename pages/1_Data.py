import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records,
)
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    conn.close()
    st.info("Run `python load_data.py` to load the database records.")
    st.stop()

# Search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)
# Filter countries by number of COVID-19 cases
if not df.empty:
    low = int(df["cases"].min())
    high = int(df["cases"].max())

    if low < high:
        chosen = st.slider(
            "COVID-19 cases range",
            low,
            high,
            (low, high)
        )

        df = df[df["cases"].between(*chosen)]
# Sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()