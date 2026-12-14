"""Check all host manifests, contained skill links and workflow metadata."""

import json
import re
from pathlib import Path

import yaml

repo = Path(__file__).resolve().parents[1]
plugin = repo / "plugins" / "anansi-data"
files = {
    str(p.relative_to(repo)): json.loads(p.read_text())
    for p in repo.rglob("*.json")
    if ".git" not in p.parts
}
portable, codex, claude = [
    json.loads((plugin / f / "plugin.json").read_text())
    for f in (".", ".codex-plugin", ".claude-plugin")
]
for field in ("name", "version", "description", "keywords"):
    assert portable[field] == codex[field] == claude[field]
interface = portable["extensions"]["com.openai"]["interface"]
assert interface == codex["interface"]
assert 0 < len(interface["shortDescription"]) <= 30
assert 1 <= len(interface["defaultPrompt"]) <= 3
assert (
    len(
        {
            json.loads((plugin / name).read_text())["mcpServers"]["anansi"]["url"]
            for name in ("mcp.json", ".mcp.json")
        }
    )
    == 1
)
for marketplace in (
    ".agents/plugins/marketplace.json",
    ".claude-plugin/marketplace.json",
):
    entry = files[marketplace]["plugins"][0]
    source = entry["source"]
    assert (
        repo / (source["path"] if isinstance(source, dict) else source)
    ).resolve() == plugin
    assert entry["name"] == plugin.name
skills = list((plugin / "skills").glob("*/SKILL.md"))
assert skills
for path in skills:
    first, front, body = path.read_text().split("---", 2)
    meta = yaml.safe_load(front)
    assert first == "" and meta["name"] == path.parent.name and body.strip(), path
    assert isinstance(meta["description"], str) and meta["description"].strip(), path
for path in plugin.rglob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if target.startswith("https://"):
            continue
        linked = (path.parent / target).resolve()
        assert linked.is_relative_to(plugin) and linked.is_file(), (path, target)
print(len(files), "JSON files,", len(skills), "skills, all package checks passed")
