
"""Automated tests for safe database initialisation."""

import sqlite3

import pytest

from app_model.initialise import initialise_database
from app_model.users import register_user, login_user


@pytest.fixture
def conn():
    """Provide an isolated database for each test."""
    connection = sqlite3.connect(":memory:")

    try:
        yield connection
    finally:
        connection.close()


def test_fresh_database_initialisation(conn):
    """A fresh database should contain users and records tables."""
    assert initialise_database(conn) is True

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    ).fetchall()

    names = {name for (name,) in tables}

    assert "users" in names
    assert "records" in names

    count = conn.execute(
        "SELECT COUNT(*) FROM records"
    ).fetchone()[0]

    assert count == 100


def test_repeated_initialisation(conn):
    """Repeated initialisation must not duplicate records."""
    assert initialise_database(conn) is True
    assert initialise_database(conn) is False

    count = conn.execute(
        "SELECT COUNT(*) FROM records"
    ).fetchone()[0]

    assert count == 100


def test_preserve_modified_records(conn):
    """Existing repository modifications must be preserved."""
    initialise_database(conn)

    conn.execute(
        "UPDATE records SET stars = ? WHERE rowid = ?",
        (999, 1)
    )
    conn.commit()

    assert initialise_database(conn) is False

    stars = conn.execute(
        "SELECT stars FROM records WHERE rowid = ?",
        (1,)
    ).fetchone()[0]

    assert stars == 999


def test_preserve_registered_users(conn):
    """Existing accounts must remain available after initialisation."""
    initialise_database(conn)

    registered, _ = register_user(
        conn, "test_user", "TemporaryTest123!"
    )

    assert registered is True
    assert initialise_database(conn) is False

    logged_in, _ = login_user(
        conn, "test_user", "TemporaryTest123!"
    )

    assert logged_in is True

    count = conn.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    assert count == 1


def test_missing_csv(conn, tmp_path):
    """A missing dataset should raise FileNotFoundError."""
    missing_csv = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        initialise_database(conn, missing_csv)

    assert not records_table_exists(conn)


def test_missing_required_columns(conn, tmp_path):
    """An incomplete dataset should raise ValueError."""
    invalid_csv = tmp_path / "invalid.csv"
    invalid_csv.write_text("name,stars\nrepo-a,100\n")

    with pytest.raises(ValueError, match="missing required columns"):
        initialise_database(conn, invalid_csv)

    assert not records_table_exists(conn)


def test_empty_dataset(conn, tmp_path):
    """An empty dataset should not create a records table."""
    empty_csv = tmp_path / "empty.csv"

    empty_csv.write_text(
        "name,description,language,stars,forks,"
        "open_issues,created_at,updated_at\n"
    )

    with pytest.raises(ValueError, match="empty dataset"):
        initialise_database(conn, empty_csv)

    assert not records_table_exists(conn)


def records_table_exists(conn):
    """Check whether the records table exists."""
    table = conn.execute(
        """
        SELECT name FROM sqlite_master
        WHERE type = ? AND name = ?
        """,
        ("table", "records")
    ).fetchone()

    return table is not None
