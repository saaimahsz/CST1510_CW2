# Analysis question:
# Which OWASP GitHub repository language category
# has the highest average number of stars?

# Findings from the collected 100-repository sample:
# Go has the highest average of 5305 stars, but only one repository.
# Python averages 2483.10 stars across 10 repositories
# and has the highest combined total of 24831 stars.
# Java is the most frequently recorded language with 13 repositories.
# 32 repositories have no recorded language and are excluded
# from language-based analysis.

# Critical evaluation:
# A higher average does not necessarily indicate greater
# overall popularity because category sizes differ.
# Small categories may produce misleading comparisons.
# GitHub stars indicate user interest rather than security quality.
# Findings represent the collected sample, not all OWASP repositories.

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.repository_analyzer import RepositoryAnalyzer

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


# Create an analyzer object using the filtered dataset
analyzer = RepositoryAnalyzer(df)


# Summary metrics
c1, c2, c3 = st.columns(3)

c1.metric("Rows", analyzer.count_repositories())
c2.metric(f"Average {value}", analyzer.average(value))
c3.metric(f"Highest {value}", analyzer.maximum(value))


# Bar charts
left, right = st.columns(2)

left.subheader(f"Rows per {category}")
left.bar_chart(analyzer.category_counts(category))

right.subheader(f"Average {value} per {category}")
right.bar_chart(
    analyzer.average_by_category(category, value)
)


# Line chart
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))

# Additional dashboard analysis
st.divider()

st.subheader("Repository Popularity by GitHub Language Category")

language_average = analyzer.average_by_category(
    "language", "stars"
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


# Top repositories analysis
st.divider()

st.subheader("Top Repositories")

ranking_measure = st.selectbox(
    "Rank repositories by",
    number_columns,
    key="ranking_measure"
)

ranking_limit = st.slider(
    "Number of repositories to display",
    min_value=1,
    max_value=20,
    value=5
)

top_repositories = analyzer.top_repositories(
    ranking_measure,
    ranking_limit
)

display_columns = ["name", ranking_measure]

if "language" in top_repositories.columns:
    display_columns.append("language")

st.dataframe(
    top_repositories[display_columns],
    hide_index=True,
    use_container_width=True
)

st.caption(
    "Repositories are ranked in descending order "
    "using the selected measure and sidebar filters."
)
