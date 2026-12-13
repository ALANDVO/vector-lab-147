"""
Test suite for replica-recon clone column logic.

Verifies:
1. clone starts at 'no' for every row
2. clone changes to 'yes' when screen's route and test pass
"""

import os
import sys
import tempfile

# Add repo to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from replica.recon import (
    initialize_features_csv,
    set_clone_yes,
    read_features_csv,
    clone_is_yes,
)


def test_clone_starts_at_no():
    """clone column initialized to 'no' for every row."""
    with tempfile.NamedTemporaryFile(suffix=".csv", mode="w", delete=False) as f:
        path = f.name

    try:
        initialize_features_csv(path, ["screen_a", "screen_b", "screen_c"])
        rows = read_features_csv(path)
        assert len(rows) == 3, f"Expected 3 rows, got {len(rows)}"
        for row in rows:
            assert row["clone"] == "no", f"Expected clone='no', got {row['clone']}"
        print("PASS: clone starts at 'no' for all rows")
    finally:
        os.unlink(path)


def test_set_clone_yes():
    """clone changes to 'yes' when screen's route and test pass."""
    with tempfile.NamedTemporaryFile(suffix=".csv", mode="w", delete=False) as f:
        path = f.name

    try:
        initialize_features_csv(path, ["screen_a", "screen_b", "screen_c"])
        # Set screen_a's clone to 'yes'
        set_clone_yes(path, "screen_a")
        rows = read_features_csv(path)
        assert rows[0]["clone"] == "yes", f"Expected screen_a clone='yes', got {rows[0]['clone']}"
        # Others should still be 'no'
        assert rows[1]["clone"] == "no", f"Expected screen_b clone='no', got {rows[1]['clone']}"
        assert rows[2]["clone"] == "no", f"Expected screen_c clone='no', got {rows[2]['clone']}"
        print("PASS: set_clone_yes works correctly")
    finally:
        os.unlink(path)


def test_clone_is_yes():
    """clone_is_yes returns True when clone is 'yes'."""
    with tempfile.NamedTemporaryFile(suffix=".csv", mode="w", delete=False) as f:
        path = f.name

    try:
        initialize_features_csv(path, ["screen_a", "screen_b"])
        # Set screen_b to 'yes'
        set_clone_yes(path, "screen_b")
        assert clone_is_yes(path, "screen_a") == False
        assert clone_is_yes(path, "screen_b") == True
        print("PASS: clone_is_yes works correctly")
    finally:
        os.unlink(path)


def test_clone_is_yes_missing_screen():
    """clone_is_yes returns False for a screen not in the CSV."""
    with tempfile.NamedTemporaryFile(suffix=".csv", mode="w", delete=False) as f:
        path = f.name

    try:
        initialize_features_csv(path, ["screen_a"])
        assert clone_is_yes(path, "screen_b") == False
        print("PASS: clone_is_yes returns False for missing screen")
    finally:
        os.unlink(path)


if __name__ == "__main__":
    test_clone_starts_at_no()
    test_set_clone_yes()
    test_clone_is_yes()
    test_clone_is_yes_missing_screen()
    print("\nAll tests passed!")
