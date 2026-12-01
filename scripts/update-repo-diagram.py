"""Regenerate the README's repository diagram from tracked paths.

The diagram is written between the START and END markers in README.md.
Paths matching IGNORE are left out so the diagram stays focused on content.
"""
from pathlib import Path
import subprocess

START = "<!-- diagram:start -->"
END = "<!-- diagram:end -->"

# A path is skipped if any of its parts starts with "." (dotfiles and
# dot-folders), or if its first part or file name is listed here.
IGNORE_TOP = {"scripts"}
IGNORE_NAMES = {"README.md"}

root = Path(__file__).resolve().parents[1]


def ignored(path):
    parts = path.split("/")
    return (
        any(part.startswith(".") for part in parts)
        or parts[0] in IGNORE_TOP
        or parts[-1] in IGNORE_NAMES
    )


def label(name):
    # Only "#" and '"' can break a quoted Mermaid label.
    return name.replace("#", "#35;").replace('"', "#quot;")


tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
files = [p for p in tracked.decode("utf-8").split("\0") if p and not ignored(p)]

# Build a nested dict: folders map to dicts, files map to None.
tree = {}
for path in files:
    *folders, name = path.split("/")
    node = tree
    for folder in folders:
        node = node.setdefault(folder, {})
    node[name] = None

lines = ["```mermaid", "flowchart LR", '    n0["brand/"]']
counter = 0


def walk(node, parent_id):
    global counter
    # Folders first, then files, each alphabetically ignoring case.
    for name in sorted(node, key=lambda n: (node[n] is None, n.lower())):
        counter += 1
        node_id = f"n{counter}"
        child = node[name]
        text = label(name) + ("/" if child is not None else "")
        lines.append(f'    {parent_id} --> {node_id}["{text}"]')
        if child is not None:
            walk(child, node_id)


walk(tree, "n0")
lines.append("```")

readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
if START not in text or END not in text:
    raise SystemExit(f"README.md must contain {START} and {END} markers.")
before, rest = text.split(START, 1)
_, after = rest.split(END, 1)
block = "\n".join(lines)
readme.write_text(f"{before}{START}\n{block}\n{END}{after}", encoding="utf-8")
