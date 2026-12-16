"""Week 12 - Topic 3 Challenge.

Unit tests for the make_table() function from my Week 8
GitHub repository data collection project.
"""

import pandas as pd
import pytest

from fetch_data import make_table


# Test 1 - Normal repository records
def test_make_table_normal_records():
    data = [
        {"name": "repo-a", "stars": 100},
        {"name": "repo-b", "stars": 50}
    ]

    result = make_table(data, None)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert result.to_dict("records") == data


# Test 2 - Records inside a dictionary
def test_make_table_records_key():
    data = {
        "items": [{"name": "repo-a", "stars": 100}]
    }

    result = make_table(data, "items")

    assert len(result) == 1
    assert result.iloc[0]["name"] == "repo-a"
    assert result.iloc[0]["stars"] == 100


# Test 3 - Nested JSON data
def test_make_table_nested_json():
    data = [
        {"name": "repo-a", "owner": {"login": "python"}}
    ]

    result = make_table(data, None)

    assert "owner.login" in result.columns
    assert result.iloc[0]["owner.login"] == "python"


# Test 4 - Edge case: empty records
def test_make_table_empty_records():
    result = make_table([], None)

    assert isinstance(result, pd.DataFrame)
    assert result.empty


# Test 5 - Invalid input: missing records key
def test_make_table_missing_key():
    data = {"items": []}

    with pytest.raises(KeyError):
        make_table(data, "repositories")
