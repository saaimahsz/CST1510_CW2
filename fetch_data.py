"""
fetch_data.py - Week 8: Get data from the GitHub API
and save it as DATA/raw.csv.

Run it: python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests


# --- Settings: GitHub repositories API ---

URL = "https://api.github.com/orgs/python/repos"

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
    data = get_data(URL, PARAMS)

    if data is None:
        return

    df = make_table(data, RECORDS_KEY)
    df = tidy_table(df, RENAME, KEEP, MUST_HAVE)

    RAW_FILE.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(RAW_FILE, index=False)

    print("Rows saved:", len(df))
    print("Columns:", list(df.columns))
    print("Saved to:", RAW_FILE)


if __name__ == "__main__":
    main()
