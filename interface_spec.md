# Virtual Sensor Interface Specification

## Scope
This document defines the virtual sensor interface for the simulated sensor monitor practice exercise. It covers the expected CSV schema, channel unit assumptions, threshold evaluation rule, and validation behavior implemented in `check.py`.

## Input Files
- `practice-data.csv`: 24 hourly records from `2026-01-01T08:00:00Z` to `2026-01-02T07:00:00Z`.
- `synthetic-data.csv`: Local test records used to check boundary values and malformed rows.
- Constraints: Synthetic data only; no credentials, personal data, or external/production endpoints.

## Schema
| Field | Type | Allowed Values / Format | Required | Notes |
| --- | --- | --- | --- | --- |
| `sample_id` | string | Prefix `SAMPLE-` or `SYNTH-` | Yes | Record identifier |
| `timestamp` | string | ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`, 20 chars, ends with `Z`, contains `T`) | Yes | Capture time |
| `sensor` | string (enum) | `voltage`, `current`, `temperature` | Yes | Virtual channel name |
| `value` | float | Numeric string parseable by `float()` | Yes | Measured reading |
| `threshold` | float | Numeric string parseable by `float()` | Yes | Limit for comparison |
| `status` | string (enum) | `open`, `pending`, `closed` | Yes | Record state |

## Unit Mapping
The input CSVs do not include a unit column, so `check.py` assigns units by channel:
- `voltage`: `V`
- `current`: `A`
- `temperature`: `C` (degrees Celsius)

## Validation & Derived Output
- Threshold rule: `over = value > threshold` (equal values return `False`).
- Rejection tags: `bad_id`, `bad_timestamp`, `bad_sensor`, `bad_status`, `bad_number`.
- Run output: `validation_output.txt` generated via `python check.py`.