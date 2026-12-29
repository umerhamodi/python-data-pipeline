# Data Quality Firewall

![screenshot](assets/screenshot.svg)

## Industry problem
Poor data quality costs organisations millions per year; duplicates, invalid emails and stale records silently poison CRM, billing and AI models.

## Solution
Python pipeline + API that validates schema, fuzzy-dedupes, quarantines bad rows, scores quality and estimates money saved before data reaches downstream systems.

## Architecture
CSV/API intake → schema validation → dedupe → quarantine with reasons → quality score → cost-avoided report.

## Run
```bash
python3 src/pipeline.py
python3 tests/test_pipeline.py
python3 backend/api.py
```

## Live app
GitHub Pages (enable Settings → Pages → Deploy from branch → main / root): https://umerhamodi.github.io/python-data-pipeline/

## Research references
- https://www.nstdata.io/wiki/cost-of-poor-data-quality
- https://amperity.com/blog/hidden-cost-of-bad-customer-data

Working tool: real inputs, browser-local save/history, JSON/CSV export, file import. Backend code included for server deployment. MIT License.

## Published industry research
- Anthropic: integration 46%, cost 43%, data 42% barriers
- Boomi: 61% data failures
- Frends: only 25.5% see real impact
- Freshworks: 25% complexity barrier

This project addresses these with runnable frontend+backend, tests and traceable output.
