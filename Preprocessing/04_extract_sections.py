import os
import re
import json
import xml.etree.ElementTree as ET
from pathlib import Path

INPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/chat"
OUTPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/processed_jsonl"

SECTION_RE = re.compile(r"^==+\s*(.*?)\s*==+", re.MULTILINE)


def split_sections(text):
    matches = list(SECTION_RE.finditer(text))
    if not matches:
        return []

    sections = []

    for i, match in enumerate(matches):
        section_title = match.group(1).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        content = text[start:end].strip()

        if not content or len(content) < 10:
            continue

        sections.append({
            "section_title": section_title,
            "content": content
        })

    return sections


def detect_platform(filename):
    name = filename.lower()
    if "wikidata" in name:
        return "wikidata"
    if "wiki" in name:
        return "wikipedia"
    return "unknown"


def process_file(filepath, output_file):
    platform = detect_platform(filepath)
    print("Processing:", filepath)

    context = ET.iterparse(filepath, events=("end",))

    with open(output_file, "w", encoding="utf-8") as out:
        for event, elem in context:
            if elem.tag.endswith("page"):
                title = elem.findtext(".//title")
                namespace = elem.findtext(".//ns")

                revision = elem.find(".//revision")
                if revision is None:
                    elem.clear()
                    continue

                text = revision.findtext("text")
                if not text:
                    elem.clear()
                    continue

                sections = split_sections(text)

                for section in sections:
                    record = {
                        "platform": platform,
                        "namespace": namespace,
                        "page_title": title,
                        "section_title": section["section_title"],
                        "content": section["content"]
                    }
                    out.write(json.dumps(record) + "\n")

                elem.clear()


def main():
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

    xml_files = []
    for root, dirs, files in os.walk(INPUT_DIR):
        for f in files:
            if f.endswith(".xml"):
                xml_files.append(os.path.join(root, f))

    print("Total files:", len(xml_files))

    for file in xml_files:
        # make output filename
        relative_path = os.path.relpath(file, INPUT_DIR)
        output_file = os.path.join(
            OUTPUT_DIR,
            relative_path.replace(".xml", ".jsonl")
        )
        # make sure the folder exists
        Path(os.path.dirname(output_file)).mkdir(parents=True, exist_ok=True)

        process_file(file, output_file)
        print("Saved:", output_file)

    print("Finished extraction.")


if __name__ == "__main__":
    main()