
"""Automated tests for GitHubRepositorySource."""

from unittest.mock import Mock, patch

import pandas as pd
import pytest
import requests

from app_model.data_source import GitHubRepositorySource


def test_default_configuration():
    source = GitHubRepositorySource()

    assert source.org == "python"
    assert source.per_page == 100
    assert source.timeout == 15
    assert source.count_records() == 0


def test_independent_objects():
    first = GitHubRepositorySource("python")
    second = GitHubRepositorySource("django", per_page=50)

    first.records.append({"name": "example"})

    assert first.org == "python"
    assert second.org == "django"
    assert second.per_page == 50
    assert second.records == []


def test_clean_valid_records():
    source = GitHubRepositorySource()

    source.records = [
        {"name": "valid-repo", "stargazers_count": 150},
        {"name": "invalid-repo", "stargazers_count": None}
    ]

    df = source.clean()

    assert len(df) == 1
    assert "stars" in df.columns
    assert df.iloc[0]["name"] == "valid-repo"
    assert df.iloc[0]["stars"] == 150


def test_clean_empty_dataset():
    source = GitHubRepositorySource()

    assert source.clean().empty


def test_missing_required_column():
    source = GitHubRepositorySource()
    source.records = [{"name": "missing-stars"}]

    with pytest.raises(ValueError, match="Required columns"):
        source.clean()


def test_invalid_star_count():
    source = GitHubRepositorySource()

    source.records = [
        {"name": "invalid-repo", "stargazers_count": "abc"}
    ]

    assert source.clean().empty


def test_save_csv(tmp_path):
    source = GitHubRepositorySource()

    source.records = [
        {"name": "test-repo", "stargazers_count": 200}
    ]

    source.clean()

    path = tmp_path / "repositories.csv"

    assert source.save_csv(path) == 1
    assert path.exists()

    df = pd.read_csv(path)

    assert df.iloc[0]["name"] == "test-repo"
    assert df.iloc[0]["stars"] == 200


def test_prevent_empty_export(tmp_path):
    source = GitHubRepositorySource()
    path = tmp_path / "empty.csv"

    with pytest.raises(ValueError, match="No cleaned data"):
        source.save_csv(path)

    assert not path.exists()


def test_successful_api_request():
    source = GitHubRepositorySource()

    response = Mock()
    response.json.return_value = [
        {"name": "example-repo", "stargazers_count": 100}
    ]

    with patch(
        "app_model.data_source.requests.get",
        return_value=response
    ) as mock_get:

        assert source.fetch() is True
        assert len(source.records) == 1

        mock_get.assert_called_once_with(
            "https://api.github.com/orgs/python/repos",
            params={"per_page": 100},
            timeout=15
        )


def test_failed_api_request():
    source = GitHubRepositorySource()

    with patch(
        "app_model.data_source.requests.get",
        side_effect=requests.exceptions.Timeout
    ):
        assert source.fetch() is False
        assert source.records == []
        assert source.dataframe.empty


def test_invalid_api_response():
    source = GitHubRepositorySource()

    response = Mock()
    response.json.return_value = {"unexpected": "response"}

    with patch(
        "app_model.data_source.requests.get",
        return_value=response
    ):
        assert source.fetch() is False
        assert source.records == []
