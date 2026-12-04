#!/bin/bash
#SBATCH --job-name=section_extract
#SBATCH --output=../logs/section_extract_%j.out
#SBATCH --error=../logs/section_extract_%j.err
#SBATCH --time=4:00:00
#SBATCH --partition=nmes_cpu,cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G

python extract_sections.py