#!/usr/bin/env python3
"""Deterministic curation for the merge-time release (no LLM, no secrets).

Usage: curate-release.py <version> <prev_tag> <date> <repo>
- Promotes `## [Unreleased]` in docs/CHANGELOG.md to `## [<version>] - <date>`.
  If [Unreleased] is empty, fills it from Conventional Commits since <prev_tag>:
  feat -> Added, fix -> Fixed, `!`/BREAKING -> Changed; chore/test/ci/docs/merge are dropped.
- Writes the release body to docs/release-notes/v<version>.md unless a
  human-curated file already exists (the local /release-notes output wins).
"""
import pathlib, re, subprocess, sys

version, prev, date, repo = sys.argv[1:5]
cl = pathlib.Path("docs/CHANGELOG.md")
text = cl.read_text()
head, rest = text.split("## [Unreleased]", 1)
nxt = re.search(r"^## \[", rest, re.M)
unreleased, tail = (rest[: nxt.start()], rest[nxt.start():]) if nxt else (rest, "")

def from_commits():
    log = subprocess.run(["git", "log", f"{prev}..HEAD", "--no-merges", "--format=%s"],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    groups = {"Added": [], "Changed": [], "Fixed": []}
    for s in log:
        m = re.match(r"^(\w+)(\([^)]*\))?(!)?:\s*(.+)$", s)
        if not m:
            continue
        kind, bang, desc = m.group(1), m.group(3), m.group(4)
        desc = desc[0].upper() + desc[1:]
        if bang:
            groups["Changed"].append(desc)
        elif kind == "feat":
            groups["Added"].append(desc)
        elif kind == "fix":
            groups["Fixed"].append(desc)
    out = ""
    for k, v in groups.items():
        if v:
            out += f"\n### {k}\n\n" + "".join(f"- {x}\n" for x in dict.fromkeys(v))
    return out

body = unreleased.strip() or from_commits().strip()
if not body:
    sys.exit("nothing to release: [Unreleased] is empty and no feat/fix commits since " + prev)
section = f"## [{version}] - {date}\n\n{body}\n\n"
cl.write_text(head + "## [Unreleased]\n\n" + section + tail.lstrip("\n"))

notes = pathlib.Path(f"docs/release-notes/v{version}.md")
if not notes.exists():
    notes.parent.mkdir(parents=True, exist_ok=True)
    notes.write_text(f"## What's new in {version}\n\n{body}\n\n"
                     f"Full changelog: https://github.com/{repo}/compare/{prev}...v{version}\n")
print(notes)
