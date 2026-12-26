#!/usr/bin/env python3
"""Check a YouTube title, description and tags against YouTube's limits.

Usage: check_metadata.py FILE
Exits 1 if there is an ERROR, 2 if the file can't be used.
"""
import re
import sys

CHAPTER = re.compile(r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\s+\S")
HASHTAG = re.compile(r"(?<![\w/&#])#\w+")


def parse(text):
    title, tags, body, in_body = "", [], [], False
    for line in text.splitlines():
        if in_body:
            body.append(line)
        elif line.startswith("TITLE:"):
            title = line[6:].strip()
        elif line.startswith("TAGS:"):
            tags = [t.strip() for t in line[5:].split(",") if t.strip()]
        elif line.startswith("DESCRIPTION:"):
            in_body = True
            if line[12:].strip():
                body.append(line[12:].strip())
    return title, tags, "\n".join(body).strip()


def check(title, tags, description):
    errors, warnings = [], []

    if not title:
        errors.append("Title is missing.")
    elif len(title) > 100:
        errors.append(f"Title is {len(title)} characters (limit 100).")
    elif len(title) > 60:
        warnings.append(f"Title is {len(title)} characters; over 60 is often cut off.")

    if not description:
        warnings.append("Description is empty.")
    size = len(description.encode("utf-8"))
    if size > 5000:
        errors.append(f"Description is {size} bytes (limit 5000).")
    if any(c in title + description for c in "<>"):
        errors.append("Title and description can't contain < or >.")

    # Tags with spaces are counted as if quoted, and commas between tags count.
    tag_size = sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)
    if tag_size > 500:
        errors.append(f"Tags use {tag_size} characters (limit 500).")

    hashtags = len(HASHTAG.findall(title + "\n" + description))
    if hashtags > 60:
        errors.append(f"{hashtags} hashtags; over 60 and YouTube ignores all of them.")
    elif hashtags > 3:
        warnings.append(f"{hashtags} hashtags; 3 is plenty.")

    times = []
    for line in description.splitlines():
        m = CHAPTER.match(line)
        if m:
            h, mins, secs = (int(x or 0) for x in m.groups())
            times.append(h * 3600 + mins * 60 + secs)
    if times:
        if times[0] != 0:
            errors.append("First chapter must start at 0:00.")
        if len(times) < 3:
            errors.append("Chapters need at least 3 timestamps.")
        gaps = [b - a for a, b in zip(times, times[1:])]
        if any(g <= 0 for g in gaps):
            errors.append("Chapters must be in increasing order.")
        elif any(g < 10 for g in gaps):
            errors.append("Each chapter must be at least 10 seconds long.")
    if re.search(r"^\s*TIME\b", description, re.M):
        errors.append("Description still has TIME placeholders.")
    return errors, warnings


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read file: {e}")
        return 2
    errors, warnings = check(*parse(text))
    for e in errors:
        print("ERROR:", e)
    for w in warnings:
        print("WARNING:", w)
    if not errors:
        print("OK: within YouTube's limits.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
