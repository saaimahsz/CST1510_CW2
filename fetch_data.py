"""
fetch_data.py - Week 8: Get data from the GitHub API
and save it as DATA/raw.csv.

Run it: python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

from app_model.data_source import GitHubRepositorySource

# --- Settings: GitHub repositories API ---

URL = "https://api.github.com/orgs/OWASP/repos"

PARAMS = {"per_page": 100}

RECORDS_KEY = None

RENAME = {
    "stargazers_count": "stars"
}

KEEP = [
    "name",
    "description",
    "language",
    "stars",
    "forks",
    "open_issues",
    "created_at",
    "updated_at"
]

MUST_HAVE = ["name", "stars"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# --- Functions ---

def get_data(url, params):
    """Ask the API for data. Return JSON, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None

def make_table(data, records_key):
    """Convert API JSON data into a pandas DataFrame."""
    if records_key is None:
        records = data
    else:
        records = data[records_key]

    return pd.json_normalize(records)

def tidy_table(df, rename, keep, must_have):
    """Clean the DataFrame and keep the required columns."""

    df = df.rename(columns=rename)

    available_columns = [
        column for column in keep if column in df.columns
    ]

    df = df[available_columns].copy()

    df = df.dropna(subset=must_have)

    return df

# --- Main program ---

def main():
    source = GitHubRepositorySource(org="OWASP", per_page=100, timeout=15)

    if not source.fetch():
        return

    try:
        df = source.clean()
        rows_saved = source.save_csv(RAW_FILE)

        print("Rows saved:", rows_saved)
        print("Columns:", list(df.columns))
        print("Saved to:", RAW_FILE)

    except (ValueError, OSError) as error:
        print("Could not process repository data:", error)


if __name__ == "__main__":
    main()
