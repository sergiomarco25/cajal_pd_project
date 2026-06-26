# Investigating Spatiotemporal Dynamics of Parkinson Disease-Associated Molecular Features Across Brain Regions

**CAJAL Advanced Neuroscience Training Course — Neuromics: Single-Cell and Spatial Omics in the Nervous System (Bordeaux, 2026)**

**Instructor:** Sergio Marco Salas (Helmholtz Munich, Germany)

## Background

Parkinson's disease (PD) is the second most common neurodegenerative disorder, yet we still lack a clear understanding of the molecular changes that unfold across the brain during progression. Although PD affects regions ranging from the brainstem to the cortex, it remains uncertain whether different cell types and circuits exhibit distinct vulnerabilities or disease-driven transcriptional programs. Recent single-cell and spatial transcriptomics studies suggest that specific neuronal subtypes, glia, and immune-related cells may activate unique stress or inflammatory pathways, but their spatial organization and relationship to clinical progression are not well defined.

In this project, we will map PD-associated molecular programs across regions and timepoints, linking them to pathological metadata (Braak stage, sex, age, etc.). By integrating spatial and single-cell data from different studies, we aim to identify cell-type-specific signatures of vulnerability and reveal how these states are organized across the diseased brain.

## Objectives

- **Identify Multicellular Programs:** Characterize coordinated transcriptional signatures across glial and neuronal populations.
- **Map Disease Progression:** Correlate these programs with Braak stages to determine their timing and abundance throughout the disease trajectory.
- **Dissociate Pathology from Gene Expression:** Evaluate the relationship between molecular programs and physical Lewy body (LB) burden.
- **Analyze Cellular Crosstalk:** Identify altered ligand-receptor interactions that drive coordination between glia and neurons in the PD striatum.
- **Assess Global vs. Regional Patterns:** Test whether striatal glial signatures are region-specific or reflected across the broader pathological spectrum.

## Methodology

- Single-nucleus RNA sequencing (snRNA-seq) preprocessing
- Spatial transcriptomics preprocessing
- Single-cell and spatial data integration
- Ligand-receptor communication analysis
- Module scoring and signature quantification
- Multi-region data integration and meta-analysis
- Histopathological and immunohistochemical correlation
- Multicellular program modeling

## How the levels work

| Level | Focus | What students do |
|-------|-------|------------------|
| **1** | scRNA-seq analysis | Analyze the multi-region snRNA-seq dataset: QC, normalization, clustering, cell type annotation, differential expression across brain regions and disease stages |
| **2** | Spatial transcriptomics | Process and analyze Xenium spatial data from the caudate/putamen cohort; spatial cell typing, neighborhood analysis, and integration with the snRNA-seq reference |
| **3** | Advanced integration | Signature identification, ligand-receptor analysis, patient heterogeneity assessment, and cross-modal integration of single-cell and spatial datasets |

## Datasets

### Core dataset: Multi-region snRNA-seq atlas

A multi-region single-nucleus transcriptomic atlas of Parkinson's disease, comprising snRNA-seq and whole-genome sequencing data across multiple brain regions and disease stages.

- **Data descriptor:** [Kamath et al., *Scientific Data* (2024)](https://www.nature.com/articles/s41597-024-04117-y)
- **Extended analysis:** [Agarwal et al. (2025)](https://pubmed.ncbi.nlm.nih.gov/40766144/)
- **Download:** [CZ CELLxGENE collection](https://cellxgene.cziscience.com/collections/d5d0df8f-4eee-49d8-a221-a288f50a1590)

### Caudate/putamen cohort: Single-cell and spatial data

A second cohort with single-cell and spatial transcriptomics (Xenium) data from the caudate and putamen.

- **References:**
  - [Martirosyan et al. (2025) — preprint](https://www.biorxiv.org/content/10.1101/2025.01.15.633167v1)
  - [Marco Salas, Kukanja et al. (2025) — preprint](https://assets-eu.researchsquare.com/files/rs-9520754/v1_covered_dadb8f6b-8423-4746-98b1-41c7ee9f5514.pdf)

#### Xenium spatial data

**PD donors:**
- [Zenodo: 15393965](https://zenodo.org/records/15393965)
- [Zenodo: 15395905](https://zenodo.org/records/15395905)
- [Zenodo: 15396670](https://zenodo.org/records/15396670)

**Healthy donors:**
- [Zenodo: 11534381](https://zenodo.org/records/11534381)
- [Zenodo: 11609973](https://zenodo.org/records/11609973)
- [Zenodo: 11612060](https://zenodo.org/records/11612060)
- [Zenodo: 11615246](https://zenodo.org/records/11615246)

### Additional references

- [Parkinson's Disease: Molecular Mechanisms and Biomarkers — *Biomolecules* (2025)](https://www.mdpi.com/2218-273X/16/1/156)

## Structure

```
notebooks/
  level1/                                  # scRNA-seq analysis
  level2/                                  # Spatial transcriptomics
  level3/                                  # Advanced integration

scripts/                                   # Data download and preparation
src/                                       # Helper utilities
docs/                                      # Background documents, progress reports
```

## Setup

```bash
git clone https://github.com/sergiomarco25/cajal_pd_project.git
cd cajal_pd_project
uv venv && uv pip install -e "."
uv run jupyter lab
```

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).
