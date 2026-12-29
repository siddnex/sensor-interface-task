# Simulated Sensor Monitor - Interface & Validation

## Overview
This folder contains the interface definition, validation script, test inputs, and recorded output for the simulated sensor monitor task.

## Contents
- `interface_spec.md` - Schema, unit mapping, and validation rules.
- `practice-data.csv` - Base dataset (24 hourly UTC rows from `2026-01-01T08:00:00Z` to `2026-01-02T07:00:00Z`).
- `synthetic-data.csv` - Local test rows covering boundary and malformed cases.
- `check.py` - Python script using only the standard library to validate inputs and compute `over`.
- `validation_output.txt` - Saved run output used as validation evidence.

## Workflow
1. Start from `practice-data.csv` and `synthetic-data.csv`.
2. Run `check.py` to verify IDs, UTC timestamp length/format, sensor/status values, numeric parsing, and `value > threshold`.
3. Write the result summary to `validation_output.txt`.

## How to Run
```powershell
cd C:\Users\siddn\OneDrive\Desktop\sensor-interface-task
python check.py