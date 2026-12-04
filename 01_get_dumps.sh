#!/bin/bash
#SBATCH --job-name=enwiki_current_dump_oct_2026
#SBATCH --output=../logs/%j.out
#SBATCH --error=../logs/%j.err
#SBATCH --time=15:00:00
#SBATCH --partition=cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G

set -euo pipefail

DATE="2026-02-01"
BASE_URL="https://dumps.wikimedia.org/other/mediawiki_content_current/enwiki/${DATE}/xml/bzip2"
OUTPUT_DIR="../dumps/enwiki_${DATE}"

mkdir -p "$OUTPUT_DIR"
cd "$OUTPUT_DIR"

echo "Generating file list..."

# Get list of all .bz2 files automatically
wget -q -O - "${BASE_URL}/" \
| grep -o 'enwiki-[^"]*\.xml\.bz2' \
| sort -u \
| sed "s|^|${BASE_URL}/|" \
> urls.txt

echo "Starting parallel download..."

# Use aria2 if available, otherwise fallback to wget
if command -v aria2c &> /dev/null; then
    aria2c -c -x16 -s16 -j6 -i urls.txt
else
    echo "aria2 not found, falling back to wget..."
    wget -c -i urls.txt
fi

echo "Download complete."
