#!/usr/bin/env sh
# End-to-end financial analysis workflow using prisma-cli and
# Documentation/datasets/financial_sample.csv.
#
# Usage:
#   sh Documentation/examples/cli/prisma_financial_workflow.sh [OUTPUT_DIR]
#
# Optional environment override:
#   PRISMA_CLI=/path/to/prisma-cli

set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DOC_DIR=$(CDPATH= cd -- "$SCRIPT_DIR/../.." && pwd)
REPO_ROOT=$(CDPATH= cd -- "$DOC_DIR/.." && pwd)

DATASET="$DOC_DIR/datasets/financial_sample.csv"
if [ ! -f "$DATASET" ]; then
    echo "error: dataset not found at $DATASET" >&2
    exit 1
fi

if [ -n "${PRISMA_CLI:-}" ]; then
    CLI="$PRISMA_CLI"
elif command -v prisma-cli >/dev/null 2>&1; then
    CLI=$(command -v prisma-cli)
elif [ -x "$REPO_ROOT/Applications/Prisma/target/debug/prisma-cli" ]; then
    CLI="$REPO_ROOT/Applications/Prisma/target/debug/prisma-cli"
elif [ -x "$REPO_ROOT/Applications/Prisma/target/release/prisma-cli" ]; then
    CLI="$REPO_ROOT/Applications/Prisma/target/release/prisma-cli"
else
    echo "error: prisma-cli binary not found; set PRISMA_CLI or build Applications/Prisma" >&2
    exit 1
fi

WORKDIR="${1:-$(mktemp -d "${TMPDIR:-/tmp}/prisma-financial.XXXXXX")}"
PROJ_DIR="$WORKDIR/financial_project"
mkdir -p "$WORKDIR"

echo "Using prisma-cli: $CLI"
echo "Workspace: $WORKDIR"

"$CLI" project init "$PROJ_DIR" --name "Financial Sample Analysis"
"$CLI" import "$PROJ_DIR" csv "$DATASET" --table Financials

echo "--- Creating and evaluating measures ---"
"$CLI" query "$PROJ_DIR" --formula "SUM(Financials[GrossSales])" --measure "Total Sales" --json
"$CLI" query "$PROJ_DIR" --formula "SUM(Financials[Profit])" --measure "Total Profit" --json
"$CLI" query "$PROJ_DIR" --formula "DIVIDE([Total Profit], [Total Sales])" --measure "Profit Margin" --json

echo "--- Breakdown by Segment ---"
"$CLI" query "$PROJ_DIR" --measure "Total Sales" --dimension "Financials[Segment]" --json
"$CLI" query "$PROJ_DIR" --measure "Profit Margin" --dimension "Financials[Segment]" --json

echo "--- Exporting CSV and PDF ---"
"$CLI" export "$PROJ_DIR" --format csv --table Financials --out "$WORKDIR/financials_export.csv" --overwrite
"$CLI" export "$PROJ_DIR" --format pdf --out "$WORKDIR/financials_report.pdf" --overwrite

echo "--- Project summary ---"
"$CLI" project info "$PROJ_DIR" --json
echo "Artifacts written to: $WORKDIR"
