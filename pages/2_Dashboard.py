# Question: Which continent has the highest average
# number of COVID-19 cases per record?

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")

require_login()

st.title("COVID-19 Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run python load_data.py")
    st.stop()

# Identify text and numerical columns
text_columns = list(
    df.select_dtypes(exclude="number").columns
)

number_columns = [
    c for c in df.select_dtypes("number").columns
    if c != "row_id"
]

# Sidebar filters
st.sidebar.header("Dashboard Filters")

category = st.sidebar.selectbox(
    "Group by (text column)",
    text_columns,
    index=text_columns.index("continent")
)

value = st.sidebar.selectbox(
    "Measure (number column)",
    number_columns,
    index=number_columns.index("cases")
)

choices = sorted(df[category].dropna().unique())

chosen = st.sidebar.multiselect(
    f"Show these {category} values",
    choices,
    default=choices
)

df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# Headline statistics
c1, c2, c3 = st.columns(3)

c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# Additional metric for the lecturer's exercise
averages = df.groupby(category)[value].mean()

highest_group = averages.idxmax()

st.metric(
    f"{category.title()} with highest average {value}",
    highest_group
)

st.divider()

# Bar charts
left, right = st.columns(2)

left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())

right.subheader(f"Average {value} per {category}")
right.bar_chart(averages)

# Line chart
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))