
"""Automated tests for RepositoryAnalyzer."""

import pandas as pd
import pytest

from app_model.repository_analyzer import RepositoryAnalyzer


@pytest.fixture
def sample_data():
    """Provide a reusable sample dataset for testing."""
    return pd.DataFrame({
        "name": ["repo-a", "repo-b", "repo-c"],
        "language": ["Python", "Python", "JavaScript"],
        "stars": [100, 200, 300],
        "forks": [50, 30, 10]
    })


def test_repository_count(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    assert analyzer.count_repositories() == 3


def test_average(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    assert analyzer.average("stars") == 200.0
    assert analyzer.average("forks") == 30.0


def test_maximum(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    assert analyzer.maximum("stars") == 300.0
    assert analyzer.maximum("forks") == 50.0


def test_category_counts(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    counts = analyzer.category_counts("language")

    assert counts["Python"] == 2
    assert counts["JavaScript"] == 1


def test_average_by_category(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    averages = analyzer.average_by_category(
        "language", "stars"
    )

    assert averages["Python"] == 150.0
    assert averages["JavaScript"] == 300.0
    assert averages.index[0] == "JavaScript"


def test_top_repositories(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    result = analyzer.top_repositories("stars", 2)

    assert len(result) == 2
    assert result["name"].tolist() == ["repo-c", "repo-b"]

    result = analyzer.top_repositories("forks", 1)

    assert result.iloc[0]["name"] == "repo-a"


def test_invalid_dataframe():
    with pytest.raises(TypeError, match="Expected a pandas DataFrame"):
        RepositoryAnalyzer("invalid dataset")


def test_missing_column(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    with pytest.raises(ValueError, match="Column not found"):
        analyzer.average("invalid_column")


def test_invalid_numerical_values():
    df = pd.DataFrame({
        "stars": [100, "abc", None]
    })

    analyzer = RepositoryAnalyzer(df)

    assert analyzer.average("stars") == 100.0
    assert analyzer.maximum("stars") == 100.0


def test_empty_dataset():
    analyzer = RepositoryAnalyzer(
        pd.DataFrame(columns=["stars"])
    )

    assert analyzer.count_repositories() == 0
    assert analyzer.average("stars") is None
    assert analyzer.maximum("stars") is None


@pytest.mark.parametrize("limit", [0, -1, 1.5, "five", True])
def test_invalid_ranking_limit(sample_data, limit):
    analyzer = RepositoryAnalyzer(sample_data)

    with pytest.raises(ValueError, match="positive integer"):
        analyzer.top_repositories("stars", limit)


def test_independent_object_state(sample_data):
    first = RepositoryAnalyzer(sample_data)
    second = RepositoryAnalyzer(sample_data)

    first.dataframe.loc[0, "stars"] = 500

    assert sample_data.loc[0, "stars"] == 100
    assert second.dataframe.loc[0, "stars"] == 100
    assert first.dataframe.loc[0, "stars"] == 500


def test_ranking_limit_exceeds_dataset(sample_data):
    analyzer = RepositoryAnalyzer(sample_data)

    result = analyzer.top_repositories("stars", 20)

    assert len(result) == 3
    assert result["stars"].tolist() == [300, 200, 100]
