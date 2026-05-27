# Round 1 Progress Report

## Completed
1. **Research** — Identified paper: Watson et al. (Cancer Cell 2024) "Fibrotic response to anti-CSF-1R therapy potentiates glioblastoma recurrence" (DOI: 10.1016/j.ccell.2024.08.012). From the Joyce lab at UNIL/EPFL Lausanne.

2. **Dataset acquisition:**
   - scRNA-seq (GSE229409): 10 samples, 41,753 cells × 32,287 genes. 3 conditions: Untreated (3 samples, 24,644 cells), 7-day post-treatment (3 samples, 11,086 cells), 14-day post-treatment (4 samples, 6,023 cells).
   - Xenium spatial (GSE266969): 3 samples, 306,740 cells × 541 genes. 3 conditions: Untreated (124,619 cells), 7-day (98,705 cells), Rebound (83,416 cells).
   - Both saved as .h5ad in data/.

3. **Project structure** — Directories created: notebooks/{level1,level2,level3}, src/cajal_utils, docs.

4. **Background document** — Written at docs/project_background.md.

5. **Python environment** — Configured with scanpy 1.12.1, squidpy 1.8.1, anndata 0.12.16.

## Remaining
- Notebook 1 (Level 1): scRNA-seq fundamentals — student + solution versions
- Notebook 2 (Level 2): Spatial integration — student + solution versions
- Notebook 3 (Level 3): Advanced extensions — student + solution versions
- Helper code library
- Didactical review and quality check
