"""Analysis utilities for spatial and single-cell data."""

import numpy as np
import pandas as pd
import scanpy as sc


def compute_nhood_composition(adata, cell_type_key, spatial_key="spatial", radius=50):
    """Compute local cell type composition for each cell based on spatial neighbors.

    Returns a DataFrame where each row is a cell and columns are cell type fractions
    in the spatial neighborhood.
    """
    import squidpy as sq

    sq.gr.spatial_neighbors(adata, coord_type="generic", radius=radius)

    cell_types = adata.obs[cell_type_key].cat.categories.tolist()
    ct_onehot = pd.get_dummies(adata.obs[cell_type_key]).values.astype(float)

    adj = adata.obsp["spatial_connectivities"]
    nhood_counts = adj @ ct_onehot

    row_sums = nhood_counts.sum(axis=1)
    row_sums[row_sums == 0] = 1
    nhood_fracs = nhood_counts / row_sums[:, np.newaxis]

    return pd.DataFrame(nhood_fracs, columns=cell_types, index=adata.obs_names)


def annotate_from_markers(adata, marker_dict, use_raw=True):
    """Score and annotate cells based on marker gene sets.

    Parameters
    ----------
    adata : AnnData
    marker_dict : dict
        {cell_type_name: [gene1, gene2, ...]}
    use_raw : bool
        Use raw expression for scoring.

    Returns
    -------
    pd.Series with cell type annotations per cell.
    """
    var_names = adata.raw.var_names if use_raw else adata.var_names

    scores = {}
    for ct_name, genes in marker_dict.items():
        existing = [g for g in genes if g in var_names]
        if len(existing) >= 2:
            score_key = f"_score_{ct_name}"
            sc.tl.score_genes(adata, gene_list=existing, score_name=score_key,
                              use_raw=use_raw)
            scores[ct_name] = adata.obs[score_key].values
            del adata.obs[score_key]

    if not scores:
        raise ValueError("No marker categories had >= 2 genes in the dataset")

    score_df = pd.DataFrame(scores, index=adata.obs_names)
    return score_df.idxmax(axis=1)
