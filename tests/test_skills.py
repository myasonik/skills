"""Checks that every skill in skills/ points at upstream text that exists.

Run: bin/test. No network.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
VENDOR = ROOT / "vendor"
NAMES = ROOT / "NAMES.md"
# Skills name the canonical checkout. A worktree (the monthly job's update branch) checks its own copy.
CANON = "/home/myasonik/Workspace/absentee/skills"
VENDOR_PATH = re.compile(re.escape(CANON) + r"/vendor/[^`\s]+")
QUOTED = re.compile(r'"([^"]+)"')
LAST_LINE = f"Where an upstream file names another skill, use `{CANON}/NAMES.md`."
# Claude Code built-in skills and Codex system skills. A user skill with one of these names hides or loses to it.
RESERVED = {"code-review", "simplify", "init", "security-review", "loop", "schedule", "run", "review",
            "imagegen", "openai-docs", "review-agent", "skill-creator", "skill-installer"}
SOURCES = {s["name"] for s in json.loads((VENDOR / "sources.json").read_text())["sources"]}


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip().strip("\"'")
    return out


def headings(path):
    """Heading texts of a Markdown file, plus XML-style tags such as <vertical-slice-rules>."""
    found = set()
    fence = False
    for line in path.read_text().splitlines():
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            found.add(m.group(1))
        for tag in re.findall(r"^\s*(<[a-z][a-z0-9-]*>)\s*$", line):
            found.add(tag)
    return found


def our_skills():
    return sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())


def references():
    """(skill, line number, vendor path, [section names]) for each vendor path that a skill names."""
    out = []
    for skill in our_skills():
        for n, line in enumerate((skill / "SKILL.md").read_text().splitlines(), 1):
            paths = VENDOR_PATH.findall(line)
            # Every double-quoted text on a line with one vendor path names a heading of that file.
            sections = QUOTED.findall(re.sub(r"`[^`]*`", "", line))
            for p in paths:
                local = str(ROOT) + p.rstrip(".,;:)")[len(CANON):]
                out.append((skill.name, n, local, sections if len(paths) == 1 or not sections else None))
    return out


def upstream_skills():
    """Upstream name -> SKILL.md path, for every SKILL.md under vendor/."""
    out = {}
    for path in sorted(VENDOR.glob("*/**/SKILL.md")):
        source = path.relative_to(VENDOR).parts[0]
        name = frontmatter(path.read_text()).get("name") or path.parent.name
        out[f"{source}:{name}"] = path
    return out


def name_rows():
    rows = {}
    for line in NAMES.read_text().splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and ":" in cells[0] and cells[0].split(":")[0] in SOURCES:
            rows[cells[0]] = cells[1]
    return rows


class Skills(unittest.TestCase):
    def test_frontmatter(self):
        names = []
        for skill in our_skills():
            meta = frontmatter((skill / "SKILL.md").read_text())
            self.assertEqual(meta.get("name"), skill.name, f"{skill.name}: frontmatter name")
            self.assertTrue(meta.get("description", "").startswith("Use when"), f"{skill.name}: description must start 'Use when'")
            self.assertLessEqual(len(meta["description"]), 1024, f"{skill.name}: description too long")
            names.append(skill.name)
        self.assertEqual(len(names), len(set(names)))
        self.assertFalse(set(names) & RESERVED, "a skill name collides with a built-in skill")
        self.assertTrue(names, "no skills")

    def test_last_line(self):
        for skill in our_skills():
            lines = [l for l in (skill / "SKILL.md").read_text().splitlines() if l.strip()]
            self.assertEqual(lines[-1], LAST_LINE, f"{skill.name}: last line")

    def test_no_old_names(self):
        old = re.compile(r"(?<![\w-])(superpowers|mattpocock-skills):[a-z]")
        for skill in our_skills():
            for n, line in enumerate((skill / "SKILL.md").read_text().splitlines(), 1):
                if "Never write the upstream names" in line:
                    continue
                self.assertFalse(old.search(line), f"{skill.name}/SKILL.md:{n}: names an old skill; use our name (NAMES.md)")

    def test_vendor_paths_exist(self):
        for skill, n, path, _ in references():
            self.assertTrue(Path(path).exists(), f"{skill}/SKILL.md:{n}: {path} does not exist")

    def test_sections_exist(self):
        for skill, n, path, sections in references():
            if sections is None:
                self.fail(f"{skill}/SKILL.md:{n}: name sections on a line with one vendor path only")
            if sections and Path(path).is_file():
                found = headings(Path(path))
                missing = {s for s in sections if s not in found
                           and not (s.endswith("...") and any(h.startswith(s[:-3]) for h in found))}
                self.assertFalse(missing, f"{skill}/SKILL.md:{n}: no heading {sorted(missing)} in {path}")

    def test_every_upstream_skill_has_a_row(self):
        rows = name_rows()
        ours = {s.name for s in our_skills()}
        missing = sorted(set(upstream_skills()) - set(rows))
        self.assertFalse(missing, f"NAMES.md has no row for {missing}; give each one of our skills or 'dropped: <reason>'")
        for upstream, target in rows.items():
            if not target.startswith("dropped"):
                self.assertIn(target, ours, f"NAMES.md: {upstream} -> {target}, which is not a skill in skills/")

    def test_every_skill_reads_upstream(self):
        used = {skill for skill, *_ in references()}
        for skill in our_skills():
            self.assertIn(skill.name, used, f"{skill.name} names no upstream file")

    def test_sol_review_runs_at_high_effort(self):
        """The owner, 2026-12-04: "Make sure sol reviews always run in high effort"."""
        text = (SKILLS / "requesting-code-review" / "SKILL.md").read_text()
        # "sol loop" from the user must still reach this skill, so its rule covers seat B alone too.
        self.assertIn('"sol loop"', frontmatter(text).get("description", "").replace("'", '"'))
        ours = text.split("\n## Our changes\n", 1)
        self.assertEqual(len(ours), 2, "requesting-code-review: no section 'Our changes'")
        rule = [l for l in ours[1].splitlines() if "`{ reasoningEffort: 'high' }`" in l]
        self.assertEqual(len(rule), 1, "requesting-code-review: one rule must pass `{ reasoningEffort: 'high' }`")
        for needed in ("`target.options`", "`delegate_task`", "every round", '"sol loop"',
                       '"Make sure sol reviews always run in high effort"', '"2. Start Sol"', '"4. Next round"'):
            self.assertIn(needed, rule[0], f"requesting-code-review: the effort rule lost {needed}")
        self.assertTrue(any(l.startswith("- Record the effort in the ledger") for l in ours[1].splitlines()),
                        "requesting-code-review: no rule records the effort in the ledger")
        found = headings(VENDOR / "tstack" / "skills" / "sol-loop" / "SKILL.md")
        for section in ("2. Start Sol", "4. Next round"):
            self.assertIn(section, found, f"sol-loop renamed {section!r}, which the effort rule names")

    def test_sources_present(self):
        for source in json.loads((VENDOR / "sources.json").read_text())["sources"]:
            self.assertTrue(source.get("commit"), f"{source['name']}: no commit; run bin/update-vendor")
            for rel in source["paths"]:
                self.assertTrue((VENDOR / source["name"] / rel).exists(), f"vendor/{source['name']}/{rel} is missing")


if __name__ == "__main__":
    unittest.main()
