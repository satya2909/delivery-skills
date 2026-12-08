"""Check portable skill metadata and exercise installation layouts in scratch space."""

from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "shape-idea": ("Outcome", "In scope", "Out of scope", "Open decisions", "Acceptance criteria"),
    "plan-work": ("First slice", "Steps", "Dependencies and blockers"),
    "handoff-work": ("Goal and reference", "Changes", "Completed", "Remaining", "Checks", "Blockers", "Next action"),
    "verify-delivery": ("Reviewed change", "Criteria", "Checks run"),
}


def validate(entry, name, headings):
    content = entry.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n---\n([\s\S]+)", content)
    assert match, f"Invalid frontmatter in {entry}"
    skill_name, description, body = match.groups()
    assert skill_name == name == entry.parent.name, f"Name mismatch in {entry}"
    assert len(description) <= 1024, f"Description exceeds limit in {entry}"
    for heading in headings:
        assert f"**{heading}**" in body, f"Missing output section {heading} in {entry}"


def main():
    for name, headings in SKILLS.items():
        source = ROOT / "skills" / name / "SKILL.md"
        assert source.is_file(), f"Missing {source.relative_to(ROOT)}"
        validate(source, name, headings)
    with TemporaryDirectory() as scratch:
        for context in ("user", "project"):
            for client in (".agents", ".claude"):
                for name, headings in SKILLS.items():
                    target = Path(scratch) / context / client / "skills" / name
                    shutil.copytree(ROOT / "skills" / name, target)
                    validate(target / "SKILL.md", name, headings)
    print("PASS: four skill contracts and sixteen staged installs")


if __name__ == "__main__":
    main()
