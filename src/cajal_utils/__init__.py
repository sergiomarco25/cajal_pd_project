"""CAJAL computational project utilities.

Helper functions for the CAJAL Advanced Neuroscience Training computational mini-project.
These simplify common operations without hiding the underlying logic.
"""

from cajal_utils.plotting import plot_spatial_celltypes, plot_gene_on_tissue
from cajal_utils.data import load_project_data, subset_condition
from cajal_utils.analysis import compute_nhood_composition, annotate_from_markers
