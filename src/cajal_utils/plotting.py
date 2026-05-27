"""Plotting utilities for spatial transcriptomics visualization."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def plot_spatial_celltypes(adata, cell_type_key="cell_type_transfer",
                           condition_key="condition", conditions=None,
                           point_size=0.1, alpha=0.4, figsize=(20, 6)):
    """Plot cell types on tissue sections, one panel per condition."""
    if conditions is None:
        conditions = adata.obs[condition_key].unique().tolist()

    cell_types = adata.obs[cell_type_key].cat.categories.tolist()
    ct_colors = dict(zip(cell_types, plt.cm.tab20.colors[:len(cell_types)]))

    fig, axes = plt.subplots(1, len(conditions), figsize=figsize)
    if len(conditions) == 1:
        axes = [axes]

    for i, cond in enumerate(conditions):
        mask = adata.obs[condition_key] == cond
        sub = adata[mask]
        colors = [ct_colors[ct] for ct in sub.obs[cell_type_key]]

        axes[i].scatter(sub.obsm["spatial"][:, 0], sub.obsm["spatial"][:, 1],
                       c=colors, s=point_size, alpha=alpha)
        axes[i].set_title(cond, fontsize=14)
        axes[i].set_aspect("equal")
        axes[i].invert_yaxis()

    legend_elements = [Patch(facecolor=ct_colors[ct], label=ct) for ct in cell_types]
    fig.legend(handles=legend_elements, loc="center right", fontsize=8,
               bbox_to_anchor=(1.12, 0.5))

    plt.tight_layout()
    return fig


def plot_gene_on_tissue(adata, gene, condition=None, condition_key="condition",
                        cmap="Reds", point_size=0.1, alpha=0.5, figsize=(8, 6)):
    """Plot a single gene's expression on tissue."""
    if condition is not None:
        adata = adata[adata.obs[condition_key] == condition]

    raw = adata.raw.to_adata() if adata.raw is not None else adata
    if gene not in raw.var_names:
        raise ValueError(f"Gene '{gene}' not found in dataset")

    expr = np.asarray(raw[:, gene].X.todense()).flatten() if hasattr(raw[:, gene].X, 'todense') else raw[:, gene].X.flatten()

    fig, ax = plt.subplots(figsize=figsize)
    vmax = np.percentile(expr[expr > 0], 95) if (expr > 0).any() else 1
    sc = ax.scatter(adata.obsm["spatial"][:, 0], adata.obsm["spatial"][:, 1],
                    c=expr, s=point_size, alpha=alpha, cmap=cmap, vmax=vmax)

    title = gene
    if condition:
        title = f"{gene} ({condition})"
    ax.set_title(title, fontsize=14)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    plt.colorbar(sc, ax=ax, shrink=0.7, label="Expression")
    plt.tight_layout()
    return fig
