#!/usr/bin/env python3
"""Validate Antigravity Smart Router plugin manifest, rules, skills, links, and portability."""

from __future__ import annotations

import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_RULE_BYTES = 24_000
MAX_SKILL_DESC_CHARS = 500
MAX_FRONTMATTER_CHARS = 1024

ALLOWED_PLUGIN_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

PERSONAL_PATH_RE = re.compile(r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/)")


def parse_simple_frontmatter(text: str, path: pathlib.Path) -> tuple[dict[str, str], str]:
    """Parse flat YAML frontmatter without third-party dependencies."""
    if not text.startswith("---\n"):
        raise AssertionError(f"{path}: missing opening YAML frontmatter delimiter '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise AssertionError(f"{path}: missing closing YAML frontmatter delimiter '---'")
    raw_fm = parts[0][4:]
    if len(raw_fm) > MAX_FRONTMATTER_CHARS:
        raise AssertionError(f"{path}: frontmatter exceeds {MAX_FRONTMATTER_CHARS} chars ({len(raw_fm)})")

    data: dict[str, str] = {}
    for line in raw_fm.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            raise AssertionError(f"{path}: malformed frontmatter line: {line!r}")
        key, val = stripped.split(":", 1)
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        data[key.strip()] = val
    return data, parts[1]


def check_relative_links(md_path: pathlib.Path) -> None:
    text = md_path.read_text(encoding="utf-8")
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = match.group(1).split("#", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "file://", "customization://", "sidecar://")):
            continue
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            raise AssertionError(f"{md_path}: broken relative link -> {target}")


def validate_plugin_json() -> None:
    manifest_path = REPO_ROOT / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    unknown = set(manifest) - ALLOWED_PLUGIN_KEYS
    if unknown:
        raise AssertionError(f"plugin.json contains unsupported top-level keys: {sorted(unknown)}")
    if not re.fullmatch(r"[a-z0-9-]+", manifest.get("name", "")):
        raise AssertionError(f"plugin.json name must be lowercase kebab-case: {manifest.get('name')!r}")
    if not manifest.get("description"):
        raise AssertionError("plugin.json missing non-empty description")
    prompts = manifest.get("suggestedPrompts", [])
    if not isinstance(prompts, list) or len(prompts) > 3:
        raise AssertionError(f"plugin.json suggestedPrompts must be a list of <= 3 items (got {len(prompts)})")
    print(f"OK plugin.json ({manifest['name']} v{manifest.get('version', 'n/a')})")


def validate_rules_and_skill() -> None:
    plugin_rule = REPO_ROOT / "rules" / "AGENTS.md"
    plugin_rule_text = plugin_rule.read_text(encoding="utf-8")
    if plugin_rule_text.startswith("---\n"):
        raise AssertionError("rules/AGENTS.md inside a plugin must NOT contain YAML frontmatter")
    if plugin_rule.stat().st_size >= MAX_RULE_BYTES:
        raise AssertionError(f"rules/AGENTS.md exceeds {MAX_RULE_BYTES} bytes")
    print(f"OK rules/AGENTS.md ({plugin_rule.stat().st_size} bytes, no frontmatter)")

    standalone_rule = REPO_ROOT / "standalone" / "smart-router.rule.md"
    fm, _ = parse_simple_frontmatter(standalone_rule.read_text(encoding="utf-8"), standalone_rule)
    if fm.get("trigger") != "always_on":
        raise AssertionError(f"standalone/smart-router.rule.md must set trigger: always_on (got {fm.get('trigger')!r})")
    if len(fm.get("description", "")) < 20:
        raise AssertionError("standalone/smart-router.rule.md description is too short")
    if standalone_rule.stat().st_size >= MAX_RULE_BYTES:
        raise AssertionError(f"standalone/smart-router.rule.md exceeds {MAX_RULE_BYTES} bytes")
    print(f"OK standalone/smart-router.rule.md ({standalone_rule.stat().st_size} bytes, trigger=always_on)")

    skill_path = REPO_ROOT / "skills" / "smart-router" / "SKILL.md"
    s_fm, _ = parse_simple_frontmatter(skill_path.read_text(encoding="utf-8"), skill_path)
    if s_fm.get("name") != "smart-router":
        raise AssertionError(f"SKILL.md name mismatch: {s_fm.get('name')!r}")
    desc = s_fm.get("description", "")
    if not desc.startswith("Use when "):
        raise AssertionError(f"SKILL.md description must start with 'Use when ': {desc!r}")
    if len(desc) > MAX_SKILL_DESC_CHARS:
        raise AssertionError(f"SKILL.md description exceeds {MAX_SKILL_DESC_CHARS} chars ({len(desc)})")
    check_relative_links(skill_path)
    print(f"OK skills/smart-router/SKILL.md ({skill_path.stat().st_size} bytes, desc={len(desc)} chars)")

    for ref in sorted((REPO_ROOT / "skills" / "smart-router" / "references").glob("*.md")):
        check_relative_links(ref)
        print(f"OK {ref.relative_to(REPO_ROOT)} ({ref.stat().st_size} bytes)")


def validate_portability() -> None:
    for path in sorted(REPO_ROOT.rglob("*")):
        if ".git" in path.parts or not path.is_file():
            continue
        if path == pathlib.Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        match = PERSONAL_PATH_RE.search(text)
        if match:
            raise AssertionError(f"Hardcoded personal path {match.group(0)!r} found in {path.relative_to(REPO_ROOT)}")
    print("OK portability scan (zero hardcoded /Users/... or /home/... paths)")


def main() -> int:
    validate_plugin_json()
    validate_rules_and_skill()
    validate_portability()
    print("ALL VALIDATION CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
