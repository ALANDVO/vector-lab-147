# Changelog

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.1 — work-in-progress checkpoint
### Added
- `mark_clone_yes_if_tests_pass` function in `replica/recon.py` — auto-sets clone to `yes` when a screen's test file exists and compiles, addressing issue #54 clone-column gap
### Changed
- Updated `replica/recon.py` with new test-integration logic

## 1.1.0 — work-in-progress checkpoint
Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint
Partial code published for continued development. Known issues: STATUS.md.

# CHANGELOG

## [2026-12-13] - Version 0.1.0
### Added
- Initial recon implementation with `clone` column management in `features.csv`
- `replica/recon.py` with `initialize_features_csv`, `set_clone_yes`, `read_features_csv`, `clone_is_yes`
- `replica/features.csv` with clone column initialized to `no`
- `test_recon_clone.py` test suite verifying clone column behavior
- `README.md` with installation and usage instructions
- `PLAN.md` for project planning and status tracking

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
