# Lab exercise:
# Which GitHub repository language category has
# the highest average number of stars?

# Findings:
# reStructuredText has the highest average of 5038 stars.
# Python has an average of 2102.09 stars.
# Repositories without a recorded language are excluded.
# A higher average does not necessarily indicate greater
# overall popularity, as category sizes may differ.

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


st.set_page_config(page_title="Dashboard", layout="wide")

require_login()

st.title("Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info(
        "The database is empty. "
        "Run `python load_data.py` in the terminal first."
    )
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
category = st.sidebar.selectbox(
    "Group by (text column)", text_columns
)

value = st.sidebar.selectbox(
    "Measure (number column)", number_columns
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


# Summary metrics
c1, c2, c3 = st.columns(3)

c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())


# Bar charts
left, right = st.columns(2)

left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())

right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())


# Line chart
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))

# Additional dashboard analysis
st.divider()

st.subheader("Repository Popularity by Programming Language")

language_average = (
    df.groupby("language")["stars"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
)

if not language_average.empty:
    top_language = language_average.idxmax()
    top_average = language_average.max()

    st.metric(
        "Language with the highest average stars",
        top_language
    )

    st.metric(
        "Average stars",
        round(top_average, 2)
    )

    st.bar_chart(language_average)

else:
    st.info("No language data available for the selected filters.")
