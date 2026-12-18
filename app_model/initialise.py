
"""Initialise the application database safely."""

from pathlib import Path

import pandas as pd

from app_model.schema import create_user_table


DEFAULT_CSV = Path(__file__).resolve().parent.parent / "DATA" / "raw.csv"


def initialise_database(conn, csv_path=DEFAULT_CSV):
    """Create required tables and import records on first use."""

    create_user_table(conn)

    existing_table = conn.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = ? AND name = ?
        """,
        ("table", "records")
    ).fetchone()

    if existing_table is not None:
        return False

    csv_path = Path(csv_path)

    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Dataset file not found: {csv_path}"
        )

    df = pd.read_csv(csv_path)

    required_columns = {
        "name",
        "description",
        "language",
        "stars",
        "forks",
        "open_issues",
        "created_at",
        "updated_at"
    }

    if not required_columns.issubset(df.columns):
        raise ValueError(
            "Dataset is missing required columns."
        )

    if df.empty:
        raise ValueError(
            "Cannot initialise from an empty dataset."
        )

    try:
        df.to_sql(
            "records",
            conn,
            if_exists="fail",
            index=False
        )

    except ValueError:
        # Another session may have created the table.
        existing_table = conn.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type = ? AND name = ?
            """,
            ("table", "records")
        ).fetchone()

        if existing_table is not None:
            return False

        raise

    return True
