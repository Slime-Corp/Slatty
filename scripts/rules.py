#!/usr/bin/env python3
"""The pages of rules, docs/rules/*.md: names those that concern a file, or checks them all.

    scripts/rules.py <path>...   the pages to read before changing these files or folders
    scripts/rules.py             checks each page (scripts/check.sh docs)

The check refuses a page of another form than docs/rules/README.md gives, too long, or citing between
backticks a path or a name of the code that is gone; what `## Not built yet` cites need not exist. Of
`module::name` it looks for the last word alone, in any file but the documents and these scripts: a name
moved to another module passes. Whether a rule is true, only a reader can tell.
"""

import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "docs" / "rules"
MOST_WORDS = 1000
CITED = re.compile(r"`([^`]+)`")
PATH = re.compile(r"(?:crates|docs|scripts|packaging|\.github)/[\w./-]+")
# What only code is called: `module::name`, `a_name`, `AType`, `name()`.
NAME = re.compile(r"(?:\w+::)*(\w+)(?:\(\))?")
CODE = re.compile(r"::|_|\(\)|[a-z][A-Z]")
NOT_BUILT = re.compile(r"^## Not built yet\n.*?(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def concerned(page):
    """The paths of the page's `Concerns:` paragraph."""
    found = re.search(r"^Concerns:(.+?)\n\n", page, re.MULTILINE | re.DOTALL)
    return CITED.findall(found[1]) if found else []


def concerns(page, asked):
    """Whether the page names `asked`, a folder above it or something below it."""
    asked = PurePosixPath(asked)
    return any(
        asked.is_relative_to(path) or PurePosixPath(path).is_relative_to(asked)
        for path in concerned(page)
    )


def faults(page, files, words):
    """What is wrong with the page, given the repository's files and every word they hold."""
    found = []
    if not page.startswith("# "):
        found.append("it does not begin with a title")
    if not concerned(page):
        found.append("no paragraph `Concerns:` names the files it is about")
    if not re.search(r"^- \*\*", page, re.MULTILINE):
        found.append("it holds no rule, `- **Name.** ...`")
    count = len(re.sub(r"\]\([^)]*\)", "]", page).split())
    if count > MOST_WORDS:
        found.append(f"{count} words, over {MOST_WORDS}: cut it by question")
    about = concerned(page)
    for cited in dict.fromkeys(about + CITED.findall(NOT_BUILT.sub("", page))):
        name = NAME.fullmatch(cited)
        if cited in about or PATH.fullmatch(cited):
            gone = not any(PurePosixPath(file).is_relative_to(cited) for file in files)
        else:
            gone = name and CODE.search(cited) and name[1] not in words
        if gone:
            found.append(f"`{cited}` is gone: correct the rule, or say that it is not built yet")
    return found


def pages():
    return {page: page.read_text() for page in sorted(PAGES.glob("*.md")) if page.name != "README.md"}


def find(asked):
    for path in asked:
        relative = os.path.relpath(path, ROOT)
        found = [str(page.relative_to(ROOT)) for page, text in pages().items() if concerns(text, relative)]
        if not os.path.exists(path):
            print(f"{path} does not exist", file=sys.stderr)
        print("\n".join(found) or f"No page concerns {relative}: docs/adr/README.md says which ADRs still rule.")


def check():
    listed = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    files = subprocess.run(listed, cwd=ROOT, capture_output=True, check=True, text=True).stdout.split("\0")
    files = [file for file in files if (ROOT / file).is_file()]
    words = set()
    for file in files:
        # A name that only documents hold is gone; so is one that only these scripts give as an example.
        if not file.endswith((".md", "scripts/rules.py", "scripts/test_rules.py")):
            words.update(re.findall(r"\w+", (ROOT / file).read_text(errors="ignore")))
    failed = [] if pages() else ["docs/rules holds no page"]
    failed += [f"{page.relative_to(ROOT)}: {fault}" for page, text in pages().items() for fault in faults(text, files, words)]
    sys.exit("\n".join(failed) or None)


if __name__ == "__main__":
    find(sys.argv[1:]) if sys.argv[1:] else check()
