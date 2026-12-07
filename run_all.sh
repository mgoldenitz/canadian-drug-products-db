#!/usr/bin/env bash
# Build the database, run the queries, draw the charts and export the Power BI
# tables, in that order. Run from Git Bash on Windows or any Unix shell.
# Set PYTHON to choose the interpreter, for example: PYTHON=py ./run_all.sh
set -euo pipefail

cd "$(dirname "$0")"
PYTHON="${PYTHON:-python}"

"$PYTHON" scripts/01_build_database.py   # reads data/raw/*.zip, writes data/dpd.db
"$PYTHON" scripts/02_run_queries.py      # writes results/*.csv
"$PYTHON" scripts/03_make_charts.py      # writes docs/images/*.png (needs matplotlib)
"$PYTHON" scripts/04_export_powerbi.py   # writes powerbi/*.csv
