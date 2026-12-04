#!/bin/bash
#SBATCH --job-name=ai_chat
#SBATCH --output=../logs/chat_ai_%j.out
#SBATCH --error=../logs/chat_ai_%j.err
#SBATCH --time=12:00:00
#SBATCH --partition=cpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=16G

python filter_ai.py