# vector-lab-147 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it,
test it for bugs, then fix what its users hate. Free, MIT.

## Overview

This repository implements the `replica-recon` skill for managing the `clone`
column in `replica/features.csv`. The `clone` column starts at `no` for every
row and gets set to `yes` when a screen's route and its test pass.

## Contact

- Website: https://alanvo.net
- X: https://x.com/alanvoasi

## Features

- **recon-clone-column**: Initialize and update the `clone` column in
  `replica/features.csv`
  - `clone` starts at `no` for every row
  - `set_clone_yes()` sets `clone` to `yes` when screen's route and test pass
  - `clone_is_yes()` checks if `clone` is `yes` for a given screen

## Repository Structure

```
vector-lab-147/
├── PLAN.md           # Plan and status tracking
├── README.md         # This file
├── CHANGELOG.md      # Change log
├── replica/
│   ├── __init__.py   # Package init
│   ├── recon.py      # Recon logic for clone column
│   └── features.csv  # Features matrix with clone column
├── test_recon_clone.py  # Test suite for recon logic
└── .gitignore
```

## Usage

```python
from replica.recon import initialize_features_csv, set_clone_yes, clone_is_yes

# Initialize features.csv with screens
initialize_features_csv("replica/features.csv", ["screen_a", "screen_b"])

# Set clone to 'yes' when screen's route and test pass
set_clone_yes("replica/features.csv", "screen_a")

# Check if clone is 'yes'
if clone_is_yes("replica/features.csv", "screen_a"):
    print("screen_a is cloned")
```

## Installation

```bash
python3 -m pip install -e .
```

## License

MIT. See LICENSE for details.

Maintainer: Alan Vo <alanvo@gmail.com>
