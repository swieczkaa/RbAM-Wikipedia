#!/bin/bash
#SBATCH --job-name=ns145_extract
#SBATCH --output=../logs/ns145_extract_%j.out
#SBATCH --error=../logs/ns145_extract_%j.err
#SBATCH --time=1:00:00
#SBATCH --partition=cpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
:'
set -euo pipefail

INPUT_DIR="../dumps/wikidatawiki_20260101"
OUTPUT_DIR="../filtered"
mkdir -p "$OUTPUT_DIR"

# Loop over all .bz2 files in INPUT_DIR
for FILE in "$INPUT_DIR"/*.bz2; do
    BASENAME=$(basename "${FILE%.bz2}")
    echo "Processing $BASENAME..."
    
    # Stream decompress and filter
    bunzip2 -c "$FILE" | python filter_ns_45.py > "$OUTPUT_DIR/${BASENAME}_ns45.xml"
    
    echo "Finished $BASENAME"
done

echo "All files processed."'
python filter_cleaned_by_timestamp.py