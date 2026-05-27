# CAJAL Computational Mini-Project — Example

This repository is an **example project** for the computational instructors of the CAJAL Advanced Neuroscience Training course "Neuromics — Single-Cell and Spatial Omics in the Nervous System" (Bordeaux, 2026).

It is meant to show one way a project could be structured — how to divide the work into levels of increasing difficulty, what balance to strike between guidance and independence, and what a complete project (student notebooks + instructor solutions) looks like in practice. Instructors should use this as inspiration and adapt the structure to their own datasets and research questions.

## The project

**Title:** Decoding the Glioblastoma Microenvironment: From Single Cells to Spatial Architecture

**Data:** scRNA-seq and Xenium spatial transcriptomics from a mouse GBM model treated with anti-CSF-1R immunotherapy (Watson et al., *Cancer Cell* 2024; [DOI](https://doi.org/10.1016/j.ccell.2024.08.012)). GEO accessions: [GSE229409](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE229409) (scRNA-seq), [GSE266969](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE266969) (Xenium).

## Structure

```
notebooks/
  level1/
    00_python_foundations_student.ipynb   # Level 0: Python/numpy/pandas basics (1 day, optional)
    01_scrna_analysis_student.ipynb       # Level 1: scRNA-seq analysis (2–3 days)
    01_scrna_analysis_solution.ipynb      # Instructor solution with verified outputs
  level2/
    02_spatial_analysis_student.ipynb     # Level 2: Reproduce paper with spatial data (2.5–3 days)
    02_spatial_analysis_solution.ipynb    # Instructor solution with verified outputs
  level3/
    03_advanced_analysis_student.ipynb    # Level 3: Independent research project (3 days)
    03_advanced_analysis_solution.ipynb   # Instructor solution (one possible approach)

scripts/                                 # Data download and preparation (reproducible)
  01_download_scrna.sh
  02_download_xenium.sh
  03_prepare_data.py

src/cajal_utils/                         # Small helper library
docs/                                    # Background document, progress reports
```

## How the levels work

| Level | Days | What students get | What students do |
|-------|------|-------------------|------------------|
| **0** | 1 | Guided exercises with code snippets to try | Learn AnnData, numpy, pandas, matplotlib, how to read docs |
| **1** | 2–3 | Descriptions of each analysis step, both scanpy and raw numpy/scipy approaches shown | Write the full scRNA-seq pipeline: QC, normalization, clustering, cell type annotation, DE |
| **2** | 2.5–3 | The paper reveal, pointers to background reading, suggested panels to reproduce | Reproduce 2–3 figures from the paper, critically evaluate discrepancies |
| **3** | 3 | Open biological questions, planning template | Design and execute an independent research question that goes beyond the paper |

The key design principle: **each level progressively withdraws guidance.** Level 0 has example code to run. Level 1 names functions and concepts but students write everything. Level 2 points to the paper and asks students to figure out the implementation. Level 3 gives only a research prompt and a blank notebook.

## For instructors

Your projects will be different from this one — different data, different biological questions, different modalities, possibly different languages or tools. That's the point. This example is not a template to fill in; it's a reference for the **pedagogical progression** and the balance between guidance and independence.

The elements worth reproducing in your own project:
- **Progressive withdrawal of scaffolding.** Early on, students get conceptual explanations and pointers to functions. By the end, they get a research question and a blank notebook. The transition should feel natural, not abrupt.
- **Students write the code, not you.** The student notebooks contain guidance, not solutions. Even in Level 1, students implement every step themselves.
- **Withholding the paper initially.** Having students analyze data before knowing the published interpretation forces genuine discovery and builds confidence. The paper reveal then becomes a moment of validation (or productive confusion).
- **Reproducing published figures as a learning device.** Trying to replicate a specific panel from a paper — and investigating why your result differs — teaches more about methods than any tutorial.
- **The leap to independence.** Level 3 asks students to formulate their own question and pursue it. This is uncomfortable but essential. They have 3 days and an instructor to help — that's enough to attempt something real.
- **Both exploratory and publication-quality figures.** Students should learn that quick-and-dirty plots for themselves and polished figures for others are different skills, both necessary.

### Solution notebooks
The solution notebooks contain **one possible solution** with fully executed outputs. The cell type annotations, parameter choices, and analytical approaches represent reasonable defaults — not the only correct answers. Students may (and should) arrive at somewhat different results depending on their choices.

## Setup

```bash
# Clone and set up environment
git clone <this-repo>
cd cajal_comp_proj
uv venv && uv pip install -e "."

# Download and prepare data (~440 MB download)
bash scripts/01_download_scrna.sh
bash scripts/02_download_xenium.sh
uv run python scripts/03_prepare_data.py

# Launch JupyterLab
uv run jupyter lab
```

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).
