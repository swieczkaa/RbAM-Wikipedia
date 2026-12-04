#!/bin/bash
#SBATCH --job-name=get_bots
#SBATCH --output=../logs/get_bots_%j.out
#SBATCH --error=../logs/get_bots_%j.err
#SBATCH --time=24:00:00
#SBATCH --partition=nmes_cpu,cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G

python get_bots.py