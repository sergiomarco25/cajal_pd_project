#!/bin/bash
# Download Xenium spatial transcriptomics data from GEO (GSE266969)
#
# 3 representative samples (1 per condition):
#   GSM8257571 - Untreated1
#   GSM8257565 - 7day1
#   GSM8257568 - Rebound1
#
# Downloads: cell matrices, spatial coordinates, gene panel info
# Skips morphology images (~2.4 GB each) and transcript tables (~300 MB each)
# Total download: ~73 MB

set -e

DATA_DIR="data/raw/xenium"
mkdir -p "$DATA_DIR"

declare -A PREFIXES
PREFIXES["GSM8257571"]="Untreated1"
PREFIXES["GSM8257565"]="7day1"
PREFIXES["GSM8257568"]="Rebound1"

SUFFIXES=("barcodes.tsv.gz" "cells.csv.gz" "features.tsv.gz" "gene_panel.json.gz" "matrix.mtx.gz")

for GSM in "${!PREFIXES[@]}"; do
    LABEL="${PREFIXES[$GSM]}"
    echo "=== ${GSM} (${LABEL}) ==="
    for SUFFIX in "${SUFFIXES[@]}"; do
        FNAME="${GSM}_${LABEL}_${SUFFIX}"
        OUTF="${DATA_DIR}/${FNAME}"
        if [ -f "$OUTF" ] && [ -s "$OUTF" ]; then
            echo "  Skip (exists): ${FNAME}"
            continue
        fi
        URL="https://www.ncbi.nlm.nih.gov/geo/download/?acc=${GSM}&format=file&file=${FNAME}"
        echo "  Downloading ${FNAME}..."
        wget -q --show-progress -O "$OUTF" "$URL" 2>&1 | tail -1
    done
done

echo ""
echo "Done."
ls -lh "$DATA_DIR"
