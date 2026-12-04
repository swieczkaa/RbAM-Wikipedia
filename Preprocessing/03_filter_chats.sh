#!/bin/bash
#SBATCH --job-name=chat_extract
#SBATCH --output=../logs/chat_extract_%j.out
#SBATCH --error=../logs/chat_extract_%j.err
#SBATCH --time=24:00:00
#SBATCH --partition=nmes_cpu,cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G

python filter_wikipedia_chat.py