#!/bin/bash
# Download scRNA-seq data from GEO (GSE229409)
#
# Watson et al. "Fibrotic response to anti-CSF-1R therapy potentiates
# glioblastoma recurrence." Cancer Cell 42, 1507-1527 (2024).
# DOI: 10.1016/j.ccell.2024.08.012
#
# 10 samples, 3 conditions (Untreated, 7day, 14day post-BLZ945 treatment)
# 10x Chromium scRNA-seq, CellRanger MEX format
# Total download: ~368 MB

set -e

DATA_DIR="data/raw"
mkdir -p "$DATA_DIR"

echo "Downloading scRNA-seq data from GEO GSE229409..."
wget -q --show-progress -O "$DATA_DIR/GSE229409_RAW.tar" \
    "https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE229409&format=file"

echo "Extracting..."
cd "$DATA_DIR"
tar xf GSE229409_RAW.tar
rm GSE229409_RAW.tar

echo ""
echo "Done. Files:"
ls -lh *.mtx.gz | wc -l
echo "samples downloaded (barcodes + features + matrix per sample)"
