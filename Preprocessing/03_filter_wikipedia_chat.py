#!/usr/bin/env python3
import os
import re

INPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/filtered_ns_145"
OUTPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/chat"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def is_relevant(title):
    if not title:
        return False

    return (
        title.startswith("Wikipedia:Village pump")
        or title.startswith("Wikipedia talk:Village pump")
        or title.startswith("Wikipedia:WikiProject")
        or title.startswith("Wikipedia talk:WikiProject")
        or title.startswith("Wikipedia talk:")
    )

for filename in os.listdir(INPUT_DIR):
    if not filename.startswith("enwiki") or not filename.endswith("_ns45.xml"):
        continue

    input_path = os.path.join(INPUT_DIR, filename)
    output_path = os.path.join(
        OUTPUT_DIR,
        filename.replace("_ns45.xml", "_chat.xml")
    )

    print(f"Processing {input_path}")
    
    with open(input_path, "r", encoding="utf-8", errors="ignore") as infile, \
         open(output_path, "w", encoding="utf-8") as outfile:

        inside_page = False
        page_buffer = []
        title = None

        outfile.write("<mediawiki>\n")

        for line in infile:
            if "<page>" in line:
                inside_page = True
                page_buffer = [line]
                title = None
                continue

            if inside_page:
                page_buffer.append(line)

                if "<title>" in line:
                    match = re.search(r"<title>(.*?)</title>", line)
                    if match:
                        title = match.group(1)

                if "</page>" in line:
                    inside_page = False

                    if is_relevant(title):
                        outfile.writelines(page_buffer)

        outfile.write("</mediawiki>\n")

    print(f"Finished {output_path}")

print("All Wikipedia files processed.")