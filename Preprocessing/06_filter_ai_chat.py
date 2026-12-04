
import os
import re
import json
from pathlib import Path

# Change to correct path
INPUT_FILE = (
    "/scratch/prj/inf_comp_arg_wikipedia/final/threads/"
    "rfc_comments.jsonl"
)

OUTPUT_WIKI = (
    "/scratch/prj/inf_comp_arg_wikipedia/final/filtered_ai_rfc/"
    "recovered_rfcs.jsonl"
)

Path(os.path.dirname(OUTPUT_WIKI)).mkdir(
    parents=True,
    exist_ok=True
)


SINGLE_WORD_KEYWORDS = {
    "ai", "llm", "llms", "chatgpt", "gpt",
    "openai", "bard", "gemini", "claude", "copilot"
}

PHRASE_KEYWORDS = [
    "a.i.",
    "generative ai",
    "gen ai",
    "large language model",
    "machine-generated",
    "ai-generated",
    "automated text",
    "text generator"
]


def is_ai_section(section_title):

    if not section_title:
        return False

    title = section_title.lower()

    # Single-word keyword match
    for kw in SINGLE_WORD_KEYWORDS:
        if re.search(
            rf'\b{re.escape(kw)}\b',
            title
        ):
            return True

    # Phrase substring match
    for phrase in PHRASE_KEYWORDS:
        if phrase in title:
            return True

    return False


total_comments = 0
ai_comments = 0
wiki_comments = 0
malformed_lines = 0

print(f"Processing: {INPUT_FILE}")

with open(INPUT_FILE, "r", encoding="utf-8") as infile, \
     open(OUTPUT_WIKI, "w", encoding="utf-8") as wiki_out:

    for line in infile:

        line = line.strip()

        if not line:
            continue

        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            malformed_lines += 1
            continue

        total_comments += 1

        section_title = data.get("section_title", "")

        # Filter by RfC section title
        if not is_ai_section(section_title):
            continue

        ai_comments += 1

        platform = data.get("platform", "").lower()

        if platform != "wikipedia":
            continue

        wiki_out.write(
            json.dumps(data, ensure_ascii=False) + "\n"
        )

        wiki_comments += 1


# Outputs

print("\nDone.")
print(f"Total comments processed: {total_comments:,}")
print(f"AI-related comments: {ai_comments:,}")
print(f"Wikipedia comments retained: {wiki_comments:,}")
print(f"Malformed lines skipped: {malformed_lines:,}")

if total_comments:
    print(
        f"AI-related proportion: "
        f"{ai_comments / total_comments:.2%}"
    )

print(f"\nOutput: {OUTPUT_WIKI}")
