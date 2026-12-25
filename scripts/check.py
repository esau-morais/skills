"""Check that the README, credits, licences and pinned sources match the files."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def frontmatter(path):
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: no frontmatter")
        return {}
    return dict(re.findall(r"^([\w-]+):[ \t]*(.*)$", match[1], re.M))


skills = {p.name: p / "SKILL.md" for p in sorted((ROOT / "skills").iterdir()) if p.is_dir()}
agents = {p.stem: p for p in sorted((ROOT / "agents").glob("*.md"))}
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))["skills"]
readme = (ROOT / "README.md").read_text(encoding="utf-8")
credits = (ROOT / "CREDITS.md").read_text(encoding="utf-8")

for name, path in [*skills.items(), *agents.items()]:
    if not path.is_file():
        errors.append(f"{path.relative_to(ROOT)}: missing")
        continue
    meta = frontmatter(path)
    if meta.get("name", "").strip("\"'") != name:
        errors.append(f"{path.relative_to(ROOT)}: name does not match {name}")
    if not meta.get("description"):
        errors.append(f"{path.relative_to(ROOT)}: no description")

rows = re.findall(r"^\| \[`([\w-]+)`\]\(([^)]+)\)", readme, re.M)
expected = {(n, f"skills/{n}/SKILL.md") for n in skills} | {(n, f"agents/{n}.md") for n in agents}
for row in sorted(expected ^ set(rows)):
    errors.append(f"README.md: table and files disagree on {row[0]} ({row[1]})")
if len(rows) != len(set(rows)):
    errors.append("README.md: a skill or agent is listed twice")

for name in sorted(set(skills) ^ set(sources)):
    errors.append(f"sources.json: does not match skills/ on {name}")

for name, source in sources.items():
    credit = next((l for l in credits.splitlines() if l.startswith(f"| `{name}` |")), "")
    if not credit:
        errors.append(f"CREDITS.md: no row for {name}")
    if source.get("own") or name not in skills:
        continue
    if f"https://github.com/{source['repo']}/tree/{source['commit']}/{source['path']}" not in credit:
        errors.append(f"CREDITS.md: {name} does not link to its pinned source")
    if source["licenseFile"] not in credit or not (ROOT / source["licenseFile"]).is_file():
        errors.append(f"{name}: licence file missing or not credited")
    tree = git("write-tree", f"--prefix=skills/{name}/").stdout.strip()
    if source.get("changes"):
        if source["changes"] not in credit:
            errors.append(f"CREDITS.md: {name} does not describe its changes")
        if tree == source["tree"]:
            errors.append(f"sources.json: {name} lists changes but matches upstream")
    elif tree != source["tree"]:
        errors.append(f"skills/{name}: differs from its pinned source")

for page, text in (("README.md", readme), ("CREDITS.md", credits)):
    for link in re.findall(r"\]\((?!https?://|#)([^)#]+)\)", text):
        if not (ROOT / link).exists():
            errors.append(f"{page}: broken link {link}")

link = git("ls-files", "-s", "--", "CLAUDE.md").stdout
if not link.startswith("120000") or git("show", ":CLAUDE.md").stdout != "AGENTS.md":
    errors.append("CLAUDE.md: must be a symlink to AGENTS.md")

if git("diff", "--name-only", "--", "skills").stdout or git(
    "ls-files", "--others", "--exclude-standard", "--", "skills"
).stdout:
    errors.append("skills/: unstaged changes, run git add first")

print("\n".join(errors) or f"OK: {len(skills)} skills, {len(agents)} agents")
sys.exit(bool(errors))
