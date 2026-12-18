
"""Analyse GitHub repository data and calculate statistics."""

import pandas as pd


class RepositoryAnalyzer:
    """Provide reusable analysis of repository datasets."""

    def __init__(self, dataframe):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError("Expected a pandas DataFrame.")

        self.dataframe = dataframe.copy()

    def count_repositories(self):
        """Return the total number of repositories."""
        return len(self.dataframe)

    def _numeric_column(self, column):
        """Validate and convert a column into numerical values."""
        if column not in self.dataframe.columns:
            raise ValueError(f"Column not found: {column}")

        return pd.to_numeric(
            self.dataframe[column], errors="coerce"
        )

    def average(self, column):
        """Calculate the average of a numerical column."""
        values = self._numeric_column(column).dropna()

        if values.empty:
            return None

        return round(float(values.mean()), 2)

    def maximum(self, column):
        """Return the highest valid numerical value."""
        values = self._numeric_column(column).dropna()

        if values.empty:
            return None

        return float(values.max())

    def category_counts(self, column):
        """Count records belonging to each category."""
        if column not in self.dataframe.columns:
            raise ValueError(f"Column not found: {column}")

        return self.dataframe[column].value_counts()

    def average_by_category(self, category, measure):
        """Calculate the average measure for each category."""
        if category not in self.dataframe.columns:
            raise ValueError(f"Column not found: {category}")

        values = self._numeric_column(measure)

        data = pd.DataFrame({
            "category": self.dataframe[category],
            "measure": values
        })

        return (
            data.groupby("category")["measure"]
            .mean()
            .dropna()
            .sort_values(ascending=False)
        )

    def top_repositories(self, column="stars", limit=5):
        """Return the highest-ranked repositories."""
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise ValueError("Limit must be a positive integer.")

        if limit <= 0:
            raise ValueError("Limit must be a positive integer.")

        data = self.dataframe.copy()
        data[column] = self._numeric_column(column)

        return (
            data.dropna(subset=[column])
            .sort_values(by=column, ascending=False)
            .head(limit)
        )
