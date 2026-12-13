"""
replica-recon: Recon step that writes replica/features.csv

The `clone` column in features.csv starts at `no` for every row and gets
filled in during the build. This module provides the recon logic that
determines when a screen's route and its test pass, setting clone to `yes`.
"""

import csv
import os
from pathlib import Path


def initialize_features_csv(path: str, screen_names: list[str]) -> None:
    """Initialize features.csv with clone column set to 'no' for all rows.

    Args:
        path: Filesystem path for features.csv
        screen_names: List of screen names to include as rows
    """
    rows = []
    for name in screen_names:
        rows.append({"screen": name, "clone": "no"})
    write_features_csv(path, rows)


def write_features_csv(path: str, rows: list[dict]) -> None:
    """Write rows to features.csv.

    Args:
        path: Filesystem path for features.csv
        rows: List of dicts with 'screen' and 'clone' keys
    """
    header = ["screen", "clone"]
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def set_clone_yes(path: str, screen_name: str) -> None:
    """Set clone to 'yes' for a specific screen in features.csv.

    This is called when the screen's route and its test pass (Step 7 of the
    recon pack).

    Args:
        path: Filesystem path for features.csv
        screen_name: Name of the screen to mark as cloned
    """
    rows = read_features_csv(path)
    updated = False
    for row in rows:
        if row["screen"] == screen_name:
            row["clone"] = "yes"
            updated = True
    if updated:
        write_features_csv(path, rows)


def read_features_csv(path: str) -> list[dict]:
    """Read features.csv and return rows as list of dicts.

    Args:
        path: Filesystem path for features.csv

    Returns:
        List of dicts with 'screen' and 'clone' keys
    """
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def clone_is_yes(path: str, screen_name: str) -> bool:
    """Check if clone is 'yes' for a specific screen.

    Args:
        path: Filesystem path for features.csv
        screen_name: Name of the screen to check

    Returns:
        True if clone is 'yes' for the screen, False otherwise
    """
    rows = read_features_csv(path)
    for row in rows:
        if row["screen"] == screen_name:
            return row["clone"] == "yes"
    return False
