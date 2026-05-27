"""Data loading and subsetting utilities."""

import scanpy as sc
from pathlib import Path


def load_project_data(data_dir="../../data"):
    """Load both scRNA-seq and spatial datasets.

    Returns (adata_sc, adata_sp) tuple.
    """
    data_path = Path(data_dir)

    adata_sc = sc.read_h5ad(data_path / "gbm_scrna_processed.h5ad")
    adata_sp = sc.read_h5ad(data_path / "gbm_xenium_processed.h5ad")

    print(f"scRNA-seq: {adata_sc.n_obs} cells, {adata_sc.n_vars} genes")
    print(f"Spatial:   {adata_sp.n_obs} cells, {adata_sp.n_vars} genes")

    return adata_sc, adata_sp


def subset_condition(adata, condition, condition_key="condition"):
    """Subset an AnnData to a specific condition, returning a copy."""
    return adata[adata.obs[condition_key] == condition].copy()
