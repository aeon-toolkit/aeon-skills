"""Validate skill metadata, marketplace manifest, imports and runnable examples."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MARKETPLACE_PATH = ROOT / ".claude-plugin" / "marketplace.json"

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
PYTHON_BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
INLINE_IMPORT_RE = re.compile(r"`(from aeon\.[^`]+ import [^`]+)`")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _skill_files() -> list[Path]:
    return sorted(SKILLS_DIR.glob("*/SKILL.md"))


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    assert match is not None, "SKILL.md must begin with YAML frontmatter"
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.startswith(" "):
            continue
        key, sep, value = line.partition(":")
        assert sep == ":", f"Malformed frontmatter line: {line!r}"
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def test_skill_directories_exist() -> None:
    files = _skill_files()
    assert files, "Expected at least one skills/<name>/SKILL.md"


@pytest.mark.parametrize("skill_path", _skill_files(), ids=lambda p: p.parent.name)
def test_skill_frontmatter(skill_path: Path) -> None:
    text = skill_path.read_text(encoding="utf-8")
    fields = _parse_frontmatter(text)

    name = fields.get("name", "")
    description = fields.get("description", "")

    assert NAME_RE.match(name), f"Invalid skill name: {name!r}"
    assert name == skill_path.parent.name, (
        f"Frontmatter name {name!r} must match directory {skill_path.parent.name!r}"
    )
    assert 20 <= len(description) <= 1024, "Description must be concise and non-empty"


def test_marketplace_manifest() -> None:
    data = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
    assert data["name"] == "aeon-skills"
    assert data["plugins"], "Marketplace must declare at least one plugin"

    declared: set[Path] = set()
    for plugin in data["plugins"]:
        for rel in plugin["skills"]:
            skill_md = (ROOT / rel / "SKILL.md").resolve()
            assert skill_md.is_file(), f"Missing skill declared in marketplace: {rel}"
            declared.add(skill_md)

    actual = {p.resolve() for p in _skill_files()}
    assert declared == actual, "Marketplace skills must match skills/*/SKILL.md"


@pytest.mark.parametrize("skill_path", _skill_files(), ids=lambda p: p.parent.name)
def test_skill_inline_imports(skill_path: Path) -> None:
    text = skill_path.read_text(encoding="utf-8")
    imports = INLINE_IMPORT_RE.findall(text)
    assert imports, f"Expected inline aeon import statements in {skill_path}"
    for stmt in imports:
        exec(compile(stmt, str(skill_path), "exec"), {})


@pytest.mark.parametrize("skill_path", _skill_files(), ids=lambda p: p.parent.name)
def test_skill_python_blocks(skill_path: Path) -> None:
    text = skill_path.read_text(encoding="utf-8")
    blocks = PYTHON_BLOCK_RE.findall(text)
    assert blocks, f"Expected runnable Python blocks in {skill_path}"
    for idx, block in enumerate(blocks, start=1):
        exec(compile(block, f"{skill_path}#block-{idx}", "exec"), {})
