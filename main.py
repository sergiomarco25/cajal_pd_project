"""CAJAL Advanced Neuroscience Training — Computational Mini-Project.

Decoding the Glioblastoma Microenvironment: From Single Cells to Spatial Architecture.

Data source:
    Watson SS, Zomer A, Fournier N, et al.
    "Fibrotic response to anti-CSF-1R therapy potentiates glioblastoma recurrence."
    Cancer Cell 42, 1507-1527 (2024).
    DOI: 10.1016/j.ccell.2024.08.012

    scRNA-seq: GEO GSE229409
    Xenium spatial: GEO GSE266969

Project structure:
    notebooks/level1/  — scRNA-seq fundamentals (QC, clustering, annotation)
    notebooks/level2/  — Spatial analysis + paper replication
    notebooks/level3/  — Advanced extensions (niches, communication, SVGs)
    src/cajal_utils/   — Helper functions
    data/              — Processed .h5ad files (not tracked in git)
    docs/              — Background document and progress reports

Each notebook has a _solution.ipynb (with outputs) and _student.ipynb (blank).
"""


def main():
    print("CAJAL Computational Mini-Project")
    print("================================")
    print()
    print("To get started, launch JupyterLab:")
    print("  uv run jupyter lab")
    print()
    print("Then open notebooks/level1/01_scrna_analysis_student.ipynb")


if __name__ == "__main__":
    main()
