"""Validate portable packaging and evaluation inputs using the Python standard library."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    skill = ROOT / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    assert len(parts) == 3 and parts[0] == "", "Missing YAML frontmatter"
    fields = {}
    for line in parts[1].strip().splitlines():
        if line and not line.startswith(" "):
            key, sep, value = line.partition(":")
            assert sep, "Invalid frontmatter field"
            fields[key] = value.strip()
    name = fields.get("name", "")
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), "Invalid skill name"
    assert len(name) <= 64, "Name too long"
    assert 0 < len(fields.get("description", "")) <= 1024, "Invalid description"
    assert fields.get("license") == "MIT", "Expected MIT license"
    assert len(text.splitlines()) < 500, "Keep the entrypoint below 500 lines"
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if "://" not in target:
            path = (ROOT / target.split("#")[0]).resolve()
            assert path.is_relative_to(ROOT), "Reference escapes skill directory"
            assert path.is_file(), f"Missing reference: {target}"
    assert "Copyright (c) 2026 Wallace Kachingwe" in (ROOT / "LICENSE").read_text()
    data = json.loads((ROOT / "evals/evals.json").read_text())
    assert data["skill_name"] == name
    ids = set()
    for case in data["evals"]:
        assert case["id"] not in ids, "Duplicate evaluation ID"
        ids.add(case["id"])
        assert case["prompt"] and case["expected_output"] and case["expectations"]
    assert len(ids) >= 3
    print(f"Packaging checks passed: {name}; {len(ids)} evaluation cases")
    print("Behavioral evaluations and accessibility conformance are not established by this check.")

if __name__ == "__main__":
    main()
