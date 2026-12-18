
"""Retrieve, process and export GitHub repository data."""

from pathlib import Path

import pandas as pd
import requests


class GitHubRepositorySource:
    """Manage data collection from the GitHub REST API."""

    def __init__(self, org="python", per_page=100, timeout=15):
        self.org = org
        self.per_page = per_page
        self.timeout = timeout
        self.records = []
        self.dataframe = pd.DataFrame()

    def fetch(self):
        """Retrieve repository data from GitHub."""
        url = f"https://api.github.com/orgs/{self.org}/repos"

        try:
            response = requests.get(
                url,
                params={"per_page": self.per_page},
                timeout=self.timeout
            )

            response.raise_for_status()
            data = response.json()

            if not isinstance(data, list):
                raise ValueError("Expected a list of repositories.")

            self.records = data
            self.dataframe = pd.DataFrame()
            return True

        except (requests.RequestException, ValueError) as error:
            self.records = []
            self.dataframe = pd.DataFrame()
            print(f"Could not retrieve repository data: {error}")
            return False

    def clean(self):
        """Convert repository data into a cleaned DataFrame."""
        if not self.records:
            self.dataframe = pd.DataFrame()
            return self.dataframe

        df = pd.json_normalize(self.records)

        df = df.rename(
            columns={"stargazers_count": "stars"}
        )

        keep = [
            "name",
            "description",
            "language",
            "stars",
            "forks",
            "open_issues",
            "created_at",
            "updated_at"
        ]

        required = ["name", "stars"]

        if not all(column in df.columns for column in required):
            raise ValueError("Required columns are missing.")

        available = [
            column for column in keep
            if column in df.columns
        ]

        df = df[available].copy()

        df["stars"] = pd.to_numeric(
            df["stars"], errors="coerce"
        )

        df = df.dropna(subset=required)

        self.dataframe = df.reset_index(drop=True)

        return self.dataframe

    def save_csv(self, path):
        """Save the cleaned dataset to a CSV file."""
        if self.dataframe.empty:
            raise ValueError("No cleaned data available to save.")

        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        self.dataframe.to_csv(path, index=False)

        return len(self.dataframe)

    def count_records(self):
        """Return the number of cleaned repository records."""
        return len(self.dataframe)
