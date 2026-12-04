#!/bin/bash
#SBATCH --job-name=comment_extract
#SBATCH --output=../logs/comment_extract_%j.out
#SBATCH --error=../logs/comment_extract_%j.err
#SBATCH --time=4:00:00
#SBATCH --partition=cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G

python sample_comments_for_labeling.py \
    --exclude sample_150_for_labeling.json \
    --sample-size 300 \
    --seed 42 \
    --output sample_300_gold.json