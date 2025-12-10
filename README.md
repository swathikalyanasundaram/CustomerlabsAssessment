# Realtime Attribution — Local DuckDB + dbt Demo

Goal: Compute First-Click and Last-Click attribution from GA4-like events locally using DuckDB + dbt-duckdb, plus a streaming demo and Streamlit dashboard.

## Quickstart

1. Create & activate venv:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install dbt-core dbt-duckdb duckdb pandas streamlit