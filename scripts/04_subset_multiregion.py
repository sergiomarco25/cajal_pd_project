import scanpy as sc
import numpy as np
import os

INPUT = "/lustre/groups/ml01/datasets/projects/2025_pdstriatum_sergio.salas/multiregion_sc/adata_multiregion_prashant.h5ad"
OUTPUT_DIR = "/lustre/groups/ml01/datasets/projects/2025_pdstriatum_sergio.salas/multiregion_sc"
OUTPUT = os.path.join(OUTPUT_DIR, "adata_multiregion_prashant_2pct.h5ad")
FRACTION = 0.02
SEED = 42

print(f"Loading {INPUT} ...")
adata = sc.read_h5ad(INPUT, backed="r")
n_total = adata.n_obs
n_subset = int(n_total * FRACTION)
print(f"Total cells: {n_total:,} — subsetting to {n_subset:,} ({FRACTION*100:.0f}%)")

rng = np.random.default_rng(SEED)
idx = np.sort(rng.choice(n_total, size=n_subset, replace=False))

adata_sub = adata[idx].to_memory()
print(f"Subset shape: {adata_sub.shape}")

print(f"Writing to {OUTPUT} ...")
adata_sub.write_h5ad(OUTPUT)
print("Done.")
