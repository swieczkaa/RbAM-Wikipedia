import os
import json
import re
import html
from pathlib import Path

BOT_FILE = "bot_usernames.txt"
bot_count = 0

# Load bot usernames
with open(BOT_FILE, "r", encoding="utf-8") as f:
    BOT_USERS = set(line.strip().lower() for line in f)

INPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/processed_jsonl"
OUTPUT_DIR = "/scratch/prj/inf_comp_arg_wikipedia/processed_comments"

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)

# --- PATTERNS ---

TIMESTAMP_PATTERN = r"\d{2}:\d{2}, \d{1,2} \w+ \d{4} \(UTC\)"

# Match username safely (no greedy .* anymore)
USER_PATTERN = re.compile(r"\[\[\s*User:([^|\]]+)", re.IGNORECASE)
USER_TALK_PATTERN = re.compile(r"\[\[\s*User talk:([^|\]]+)", re.IGNORECASE)
CONTRIB_PATTERN = re.compile(r"\[\[\s*Special:Contributions/([^|\]]+)", re.IGNORECASE)

TIMESTAMP_REGEX = re.compile(TIMESTAMP_PATTERN)


def split_comments(text):
    parts = re.split(f"({TIMESTAMP_PATTERN})", text)

    comments = []
    current = ""

    for part in parts:
        if re.match(TIMESTAMP_PATTERN, part):
            current += part
            comments.append(current.strip())
            current = ""
        else:
            current += part

    if current.strip():
        comments.append(current.strip())

    return comments


def extract_user_and_time(comment):
    # --- extract timestamp (last one is safest) ---
    timestamps = TIMESTAMP_REGEX.findall(comment)
    timestamp = timestamps[-1] if timestamps else None

    # --- extract ALL possible usernames ---
    candidates = []
    candidates += USER_PATTERN.findall(comment)
    candidates += USER_TALK_PATTERN.findall(comment)
    candidates += CONTRIB_PATTERN.findall(comment)

    # --- take LAST match (signature at end) ---
    if candidates:
        user = html.unescape(candidates[-1]).strip()
    else:
        user = "no user"

    return user, timestamp


def clean_comment_text(comment):
    # remove timestamps
    comment = TIMESTAMP_REGEX.sub("", comment)

    # remove signature links (basic cleanup, not destructive)
    comment = re.sub(r"\[\[\s*(User|User talk|Special:Contributions):[^\]]+\]\]", "", comment, flags=re.IGNORECASE)

    return comment.strip()


# ---- PROCESS ALL FILES ----
files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".jsonl")]

print(f"Found {len(files)} files")

for filename in files:

    input_path = os.path.join(INPUT_DIR, filename)
    output_path = os.path.join(OUTPUT_DIR, filename)

    print(f"Processing: {filename}")

    with open(input_path, "r", encoding="utf-8") as infile, \
         open(output_path, "w", encoding="utf-8") as outfile:

        for line in infile:
            data = json.loads(line)

            comments = split_comments(data["content"])

            for c in comments:

                user, timestamp = extract_user_and_time(c)
                user_normalized = user.lower().strip() if user else "no user"

                # Remove bots
                if user_normalized in BOT_USERS:
                    bot_count += 1
                    continue

                clean_text = clean_comment_text(c)

                if not clean_text:
                    continue

                record = {
                    "platform": data.get("platform"),
                    "namespace": data.get("namespace"),
                    "page_title": data.get("page_title"),
                    "section_title": data.get("section_title"),
                    "user": user_normalized,
                    "timestamp": timestamp,
                    "comment": clean_text
                }

                outfile.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Finished processing file: {filename}")

print("All files processed.")
print("Bots removed:", bot_count)