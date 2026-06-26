#!/bin/bash
#SBATCH --job-name=subset_multiregion
#SBATCH --nodes=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=120G
#SBATCH --time=02:00:00
#SBATCH --output=logs/subset_multiregion_%j.out
#SBATCH --error=logs/subset_multiregion_%j.err
#SBATCH --nice=10000
#SBATCH --partition=cpu_p
#SBATCH --qos=cpu_normal

PROJECT_DIR="/home/icb/sergio.salas/notebooks/cajal_neuromics/cajal_pd_project"

mkdir -p "$PROJECT_DIR/logs"

source $(conda info --base)/etc/profile.d/conda.sh
conda activate troutpy_drvi

python "$PROJECT_DIR/scripts/04_subset_multiregion.py"
