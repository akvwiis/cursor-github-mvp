# PR: Add input validation and version flag

## Summary

- Added `src/validators.py` with input checks for km and Celsius commands
- Reject negative distances and temperatures below absolute zero (-273.15 °C)
- Added `--version` flag to the CLI
- Updated README with validation behavior description

## Test plan

- [x] `python src/app.py km 10` — converts successfully
- [x] `python src/app.py km -5` — prints error to stderr
- [x] `python src/app.py c 25` — converts successfully
- [x] `python src/app.py --version` — prints version 0.2.0
