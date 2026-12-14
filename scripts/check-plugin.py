#!/usr/bin/env python3
"""Static checks for this repo's plugins. Run from anywhere: python3 scripts/check-plugin.py

- every ${CLAUDE_PLUGIN_ROOT}/<path> named in a md, json, sh or py file exists
- every relative markdown link, and every backticked path that starts with ../, resolves (templates/ excepted)
- every JSON file parses
- every skills/<name>/SKILL.md has frontmatter with `name` (equal to its folder) and `description`
- every shell script passes `bash -n`, every Python file compiles
- every os.path.join(ROOT, '<literal>', ...) path in hooks/scripts exists
- every principle-* skill is indexed in skills/engage/SKILL.md, and in skills/engage/references/principles.md by its description
- a change to any file but the top-level README.md, NOTICE.md, LICENSES/ and .gitignore raises the version in
  .claude-plugin/plugin.json above the one at the merge base with main: claude plugin update installs only a new version
Prints one FAIL line per problem and exits 1 when there is any.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []


def tracked():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if os.path.isfile(os.path.join(ROOT, f))]


def is_shell(path, text):
    return path.endswith(".sh") or re.match(r"#!.*\b(ba)?sh\b", text.split("\n", 1)[0] or "")


def is_python(path, text):
    return path.endswith(".py") or re.match(r"#!.*python", text.split("\n", 1)[0] or "")


PLUGIN_PATH = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./<>-]+)")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
TICK_REL = re.compile(r"`(\.\./[^`\s]+)`")
PLACEHOLDER = re.compile(r"[<>*${}]")


def check_path(src, target, base):
    target = target.split("#", 1)[0].split("?", 1)[0].rstrip(".,:;")
    if not target or PLACEHOLDER.search(target) or re.match(r"^[a-z][a-z0-9+.-]*:", target):
        return
    full = os.path.normpath(os.path.join(base, target))
    if not os.path.exists(full):
        problems.append(f"{src}: {target} does not exist")


files = tracked()
for f in files:
    path = os.path.join(ROOT, f)
    try:
        text = open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        continue
    if f.endswith((".md", ".json", ".sh", ".py")) or is_shell(f, text) or is_python(f, text):
        for m in PLUGIN_PATH.finditer(text):
            check_path(f, m.group(1), ROOT)
    if f.endswith(".md") and "/templates/" not in f:
        for m in MD_LINK.finditer(text):
            check_path(f, m.group(1), os.path.dirname(path))
        for m in TICK_REL.finditer(text):
            check_path(f, m.group(1), os.path.dirname(path))
    if f.endswith(".json"):
        try:
            json.loads(text)
        except ValueError as e:
            problems.append(f"{f}: invalid JSON ({e})")
    if re.fullmatch(r"skills/[^/]+/SKILL\.md", f):
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        folder = f.split("/")[1]
        name = re.search(r"^name:\s*(.+)$", fm.group(1), re.M) if fm else None
        if not fm or not name or not re.search(r"^description:", fm.group(1), re.M):
            problems.append(f"{f}: frontmatter needs name and description")
        elif name.group(1).strip().strip("'\"") != folder:
            problems.append(f"{f}: name {name.group(1).strip()} is not its folder name {folder}")
    if is_shell(f, text) and not f.endswith((".md", ".json", ".ts", ".tsx", ".py")):
        r = subprocess.run(["bash", "-n", path], capture_output=True, text=True)
        if r.returncode:
            problems.append(f"{f}: bash -n failed: {r.stderr.strip()}")
    if is_python(f, text) and not f.endswith((".md", ".json")):
        try:
            compile(text, f, "exec")
        except SyntaxError as e:
            problems.append(f"{f}: does not compile: {e}")

JOIN = re.compile(r"os\.path\.join\(ROOT((?:,\s*'[^']+')+)\)")
for f in files:
    if f.startswith("hooks/scripts/") and f.endswith(".py"):
        for m in JOIN.finditer(open(os.path.join(ROOT, f), encoding="utf-8").read()):
            parts = re.findall(r"'([^']+)'", m.group(1))
            if not os.path.exists(os.path.join(ROOT, *parts)):
                problems.append(f"{f}: {'/'.join(parts)} does not exist")

principles = sorted({f.split("/")[1] for f in files if re.fullmatch(r"skills/principle-[^/]+/SKILL\.md", f)})
engage = open(os.path.join(ROOT, "skills/engage/SKILL.md"), encoding="utf-8").read()
index = open(os.path.join(ROOT, "skills/engage/references/principles.md"), encoding="utf-8").read()
for name in principles:
    short = name[len("principle-"):]
    if f"**{short}**" not in index:
        problems.append(f"skills/engage/references/principles.md: no line for {name}")
    else:
        fm = open(os.path.join(ROOT, "skills", name, "SKILL.md"), encoding="utf-8").read().split("---")[1]
        desc = re.search(r"^description:\s*(.*)$", fm, re.M).group(1).strip()
        if desc in (">-", ">"):
            desc = " ".join(l.strip() for l in fm.split("description:")[1].split("\n")[1:] if l.startswith("  "))
        desc = desc.strip('"').replace('\\"', '"')
        if f"- **{short}**: {desc}" not in index:
            problems.append(f"skills/engage/references/principles.md: the line for {name} is not its description")
    if f"../{name}/SKILL.md" not in engage and not re.search(
        r"\*\*" + r"[^*]*".join(re.escape(w) for w in short.split("-")) + r"[^*]*\*\*", engage, re.I
    ):
        problems.append(f"skills/engage/SKILL.md: Principles section does not name {name}")

UNVERSIONED = ("README.md", "NOTICE.md", "LICENSES/", ".gitignore")
MANIFEST = ".claude-plugin/plugin.json"


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def semver(text):
    return tuple(int(n) for n in re.match(r"(\d+)\.(\d+)\.(\d+)", json.loads(text)["version"]).groups())


base = git("merge-base", "HEAD", "origin/main") or git("merge-base", "HEAD", "main")
base_manifest = base and git("show", f"{base}:{MANIFEST}")
if base_manifest:
    changed = set((git("diff", "--name-only", base) or "").splitlines())
    changed |= set((git("ls-files", "--others", "--exclude-standard") or "").splitlines())
    shipped = sorted(f for f in changed if f and f != MANIFEST and not f.startswith(UNVERSIONED))
    try:
        old, new = semver(base_manifest), semver(open(os.path.join(ROOT, MANIFEST), encoding="utf-8").read())
    except (ValueError, KeyError, AttributeError):
        old = new = None
    if shipped and old and new <= old:
        more = f" and {len(shipped) - 1} more" if len(shipped) > 1 else ""
        problems.append(
            f"{MANIFEST}: version {'.'.join(map(str, new))} is not above {'.'.join(map(str, old))} at {base[:7]},"
            f" but {shipped[0]}{more} changed; claude plugin update installs only a new version"
        )

for p in problems:
    print(f"FAIL {p}")
print(f"checked {len(files)} files, {len(problems)} problems")
sys.exit(1 if problems else 0)
