# Python Data Pipeline

Dependency-free Python ETL that validates CSV sales data, quarantines bad rows, deduplicates, and emits a JSON quality report.

![Project screenshot](assets/screenshot.svg)

## Architecture
Extract CSV → schema/type validation → dedupe by order id → aggregate revenue by category → JSON report with quarantine reasons.

## Run
```bash
python3 -m src.pipeline data/sample.csv out/report.json
```

## Test
```bash
python3 -m unittest discover -s tests -v
```

## What this demonstrates
- Production-style structure, validation and error handling
- Automated tests with no paid service required for the demo
- Clear configuration through environment variables where applicable
- Honest scope: demo data is labelled and no fake customers or metrics are claimed

Built by Muhammad Umer Mubarik.
