# Decoding the Glioblastoma Microenvironment: From Single Cells to Spatial Architecture

## CAJAL Advanced Neuroscience Training — Computational Mini-Project

### Background

Glioblastoma (GBM) is the most aggressive primary brain tumor in adults, with a median survival of approximately 15 months despite surgery, radiation, and chemotherapy. A defining feature of GBM is its extreme cellular heterogeneity: tumors contain not only malignant cells in diverse transcriptional states, but also a rich tumor microenvironment (TME) composed of resident brain cells (microglia, astrocytes, oligodendrocytes, neurons) and infiltrating immune cells (macrophages, T cells). Understanding how these diverse populations interact — and how the tumor reshapes its local niche — is central to developing better therapies.

Recent advances in single-cell RNA sequencing (scRNA-seq) and spatial transcriptomics have transformed our ability to dissect this complexity. scRNA-seq captures the transcriptome of individual cells, enabling unbiased discovery of cell types and states. Spatial transcriptomics technologies like 10x Genomics Xenium map gene expression directly onto tissue sections at single-cell resolution, preserving the spatial context that is lost in dissociation-based methods. Together, these two complementary modalities provide a powerful framework for understanding tumor biology.

### The Dataset

In this project, you will analyze single-cell and spatial transcriptomics data from a **mouse glioblastoma model**. The dataset includes:

- **scRNA-seq data** (10x Chromium): Gene expression profiles of individual cells dissociated from GBM tumors and surrounding brain tissue under different treatment conditions
- **Spatial transcriptomics data** (10x Xenium): In situ gene expression maps of GBM tumor sections at subcellular resolution

The data comes from a preclinical study in which GBM-bearing mice were treated with an immunotherapy targeting tumor-associated macrophages (anti-CSF-1R therapy). Samples were collected at different timepoints to study how the tumor microenvironment changes in response to treatment. The conditions include:
- **Untreated** tumors (baseline)
- **7 days** post-treatment (early response)
- **14 days** post-treatment (late response, scRNA-seq only)
- **28 days** post-treatment (extended response, spatial only)
- **Rebound** tumors (recurrence after initial response, spatial only)

**Important:** For Level 1 of this project, you will NOT be told which paper this data comes from. The goal is for you to discover the biology in the data through your own analysis, not by reading someone else's interpretation. Please resist the temptation to look up the dataset. In Level 2, the source paper will be revealed.

### Project Overview

This project is organized into **three levels of increasing difficulty**, each implemented as a Jupyter notebook:

#### Level 1 — Cellular Census (Estimated: 2 days)
*"What cell types are present in the GBM microenvironment, and how does treatment change them?"*

You will learn the foundations of single-cell transcriptomics analysis:
- Loading and exploring scRNA-seq data (AnnData format)
- Quality control and preprocessing
- Dimensionality reduction (PCA, UMAP)
- Unsupervised clustering
- Cell type annotation using marker genes
- Basic differential expression analysis

By the end, you will have a comprehensive map of the cell populations in the GBM microenvironment.

#### Level 2 — Spatial Context (Estimated: 2.5 days)
*"How are cell types organized in space, and what spatial patterns emerge after treatment?"*

You will learn spatial transcriptomics analysis:
- Loading and exploring Xenium spatial data
- Spatial visualization and mapping
- Integration of scRNA-seq annotations with spatial data
- Spatial neighborhood analysis (which cell types are near each other?)
- Spatially variable gene detection
- Comparison of spatial organization across treatment conditions

The source paper will be revealed, and you will replicate and extend key findings.

#### Level 3 — Beyond the Map (Estimated: 3 days)
*"Can you discover something new about the tumor microenvironment?"*

You will tackle open-ended, ambitious analyses:
- Cell-cell communication inference in spatial context
- Niche characterization and spatial domain identification
- Cross-condition modeling of microenvironment remodeling
- Custom analyses of your design

This level requires creativity and independent thinking. There is no single correct answer. Multiple approaches are valid, and partial results are expected and valued.

### Technical Setup

**Language:** Python (primary), with standard scientific computing libraries

**Key libraries:**
- `scanpy` — single-cell analysis (clustering, DE, visualization)
- `squidpy` — spatial transcriptomics analysis
- `anndata` — data structures for single-cell/spatial data
- `matplotlib`, `seaborn` — visualization
- `numpy`, `pandas`, `scipy` — data manipulation and statistics

**Computing environment:** A pre-configured Python environment is provided. All dependencies are managed with `uv`. GPU access is available for computationally intensive tasks.

**AI assistance:** You have access to Claude/ChatGPT for coding help. Use AI tools as a learning accelerator, not as a replacement for understanding. If the AI suggests a function or method you don't understand, take a moment to learn what it does before using it.

### What You Will Learn

By completing this project, you will gain hands-on experience with:
1. The standard scRNA-seq analysis pipeline (widely applicable beyond GBM)
2. Spatial transcriptomics data analysis (a rapidly growing field)
3. Integration of multi-modal omics data
4. Critical thinking about biological data (quality control, batch effects, technical vs. biological variation)
5. Scientific visualization and figure-making
6. Reproducible computational workflows

### Tips for Success

- **Plot early, plot often.** Visualization is your most powerful tool for understanding data. Don't write long blocks of code without looking at the output.
- **Check intermediate results.** Print shapes, head of dataframes, summary statistics. Trust but verify.
- **Don't be afraid to experiment.** Change parameters, try different approaches, see what happens. This is how you build intuition.
- **Ask "why" at every step.** Why do we normalize? Why these QC thresholds? Why does this cluster appear? Understanding the reasoning makes the methods transferable to your own projects.
- **Document your reasoning.** Use markdown cells in the notebook to write down what you observe and why you made certain choices. This is how real analysis works.
- **It's OK if Level 3 doesn't "work."** Ambitious analyses often fail or produce ambiguous results. The process of trying, thinking critically about why something didn't work, and adjusting your approach is the most valuable learning experience.

### Notation and Conventions

Throughout the notebooks, you will encounter the following markers:

- 🔬 **TASK:** An analysis task for you to complete. Read the instructions carefully.
- 💡 **HINT:** A helpful pointer if you're stuck.
- ❓ **QUESTION:** A conceptual question for you to think about and discuss.
- ⚠️ **CHECKPOINT:** Compare your results with the expected output to make sure you're on track.

### Getting Started

1. **Environment:** All dependencies are pre-installed. Start JupyterLab with:
   ```
   uv run jupyter lab
   ```
2. **Data:** The datasets are pre-loaded in the `data/` directory as `.h5ad` files. You do not need to download anything.
3. **Notebooks:** Open `notebooks/level1/01_scrna_analysis_student.ipynb` to begin.
4. **Memory:** The spatial dataset is large. Consider closing the Level 1 kernel before starting Level 2 to free memory.

### Time Guidance

| Section | Estimated time |
|---------|---------------|
| Level 1, Sections 1-4 (loading, QC, preprocessing, PCA/UMAP) | ~3 hours |
| Level 1, Sections 5-6 (clustering, annotation) | ~4 hours |
| Level 1, Sections 7-8 (composition, DE analysis) | ~3 hours |
| Level 2, Sections 1-5 (spatial data, label transfer, visualization) | ~5 hours |
| Level 2, Sections 6-9 (neighborhoods, paper reveal, fibrosis) | ~5 hours |
| Level 3, Parts A-C (niches, communication, SVGs) | ~8 hours |
| Level 3, Part D + presentation prep | ~10 hours |

### References

References will be provided progressively as you advance through the levels. For Level 1, you should rely on:
- The [scanpy documentation](https://scanpy.readthedocs.io/)
- The [Single-cell best practices book](https://www.sc-best-practices.org/) (Chapters 1-9)
- Your instructors and fellow students
