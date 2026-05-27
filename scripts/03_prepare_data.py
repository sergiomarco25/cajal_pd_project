"""Prepare downloaded GEO data into h5ad files for the project.

Reads CellRanger MEX files (scRNA-seq) and Xenium outputs (spatial),
combines samples, and saves as AnnData h5ad files in data/.

Run after 01_download_scrna.sh and 02_download_xenium.sh:
    uv run python scripts/03_prepare_data.py
"""

import scanpy as sc
import anndata as ad
import pandas as pd
import numpy as np
from scipy.io import mmread
from pathlib import Path

RAW_DIR = Path("data/raw")
OUT_DIR = Path("data")
OUT_DIR.mkdir(exist_ok=True)

# ---- scRNA-seq ----

SCRNA_SAMPLES = {
    "GSM7162888_KSO06_41390-14d": {"sample_id": "41390", "condition": "14d"},
    "GSM7162889_KSO06_41397-7d":  {"sample_id": "41397", "condition": "7d"},
    "GSM7162890_KSO06_41405-7d":  {"sample_id": "41405", "condition": "7d"},
    "GSM7162891_KSO06_41407-14d": {"sample_id": "41407", "condition": "14d"},
    "GSM7162892_KSO06_41415-UT":  {"sample_id": "41415", "condition": "UT"},
    "GSM7162893_KSO06_41420-UT":  {"sample_id": "41420", "condition": "UT"},
    "GSM7162894_KSO06_42358-7d":  {"sample_id": "42358", "condition": "7d"},
    "GSM7162895_KSO06_42668-UT":  {"sample_id": "42668", "condition": "UT"},
    "GSM7162896_KSO06_42669-14d": {"sample_id": "42669", "condition": "14d"},
    "GSM7162897_KSO06_42670-14d": {"sample_id": "42670", "condition": "14d"},
}

print("=== Preparing scRNA-seq data ===")
adatas = []
for prefix, meta in SCRNA_SAMPLES.items():
    print(f"  Loading {prefix} ({meta['condition']})...")
    barcodes = pd.read_csv(RAW_DIR / f"{prefix}_barcodes.tsv.gz", header=None, sep="\t")
    features = pd.read_csv(RAW_DIR / f"{prefix}_features.tsv.gz", header=None, sep="\t")
    X = mmread(str(RAW_DIR / f"{prefix}_matrix.mtx.gz")).T.tocsr()

    obs = pd.DataFrame(index=[f"{meta['sample_id']}_{bc}" for bc in barcodes[0].values])
    obs["sample_id"] = meta["sample_id"]
    obs["condition"] = meta["condition"]

    var = pd.DataFrame(index=features[1].values)
    var["gene_ids"] = features[0].values
    if features.shape[1] > 2:
        var["feature_types"] = features[2].values

    adata = ad.AnnData(X=X, obs=obs, var=var)
    adata.var_names_make_unique()
    print(f"    {adata.n_obs} cells, {adata.n_vars} genes")
    adatas.append(adata)

adata_sc = ad.concat(adatas, join="outer")
adata_sc.obs_names_make_unique()

out_sc = OUT_DIR / "gbm_scrna_raw.h5ad"
print(f"\nCombined: {adata_sc.n_obs} cells, {adata_sc.n_vars} genes")
print(f"Saving to {out_sc}...")
adata_sc.write_h5ad(out_sc)
print(f"Done ({out_sc.stat().st_size / 1e6:.0f} MB)")

# ---- Xenium spatial ----

XENIUM_SAMPLES = {
    "Untreated1": {"gsm": "GSM8257571", "condition": "Untreated"},
    "7day1":      {"gsm": "GSM8257565", "condition": "7day"},
    "Rebound1":   {"gsm": "GSM8257568", "condition": "Rebound"},
}

print("\n=== Preparing Xenium spatial data ===")
xenium_dir = RAW_DIR / "xenium"
adatas_sp = []

for label, meta in XENIUM_SAMPLES.items():
    gsm = meta["gsm"]
    prefix = f"{gsm}_{label}"
    print(f"  Loading {label} ({meta['condition']})...")

    X = mmread(str(xenium_dir / f"{prefix}_matrix.mtx.gz")).T.tocsr()
    barcodes = pd.read_csv(xenium_dir / f"{prefix}_barcodes.tsv.gz", header=None, sep="\t")
    features = pd.read_csv(xenium_dir / f"{prefix}_features.tsv.gz", header=None, sep="\t")
    cells = pd.read_csv(xenium_dir / f"{prefix}_cells.csv.gz")

    obs = pd.DataFrame(index=[f"{label}_{bc}" for bc in barcodes[0].values])
    obs["sample"] = label
    obs["condition"] = meta["condition"]

    var = pd.DataFrame(index=features[1].values)
    var["gene_ids"] = features[0].values
    if features.shape[1] > 2:
        var["feature_types"] = features[2].values

    adata = ad.AnnData(X=X, obs=obs, var=var)
    adata.var_names_make_unique()

    if len(cells) == len(adata):
        for col in cells.columns:
            if col != "cell_id":
                adata.obs[col] = cells[col].values
        spatial = np.column_stack([cells["x_centroid"].values, cells["y_centroid"].values])
        adata.obsm["spatial"] = spatial

    print(f"    {adata.n_obs} cells, {adata.n_vars} genes")
    adatas_sp.append(adata)

adata_sp = ad.concat(adatas_sp, join="outer")
adata_sp.obs_names_make_unique()

out_sp = OUT_DIR / "gbm_xenium_raw.h5ad"
print(f"\nCombined: {adata_sp.n_obs} cells, {adata_sp.n_vars} genes")
print(f"Saving to {out_sp}...")
adata_sp.write_h5ad(out_sp)
print(f"Done ({out_sp.stat().st_size / 1e6:.0f} MB)")
