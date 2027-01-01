from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.sample_rules import rules, sample, snapshot


class SampleRulesTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def before(self, *paths: Path) -> Path:
        baseline = snapshot(list(paths))
        self.addCleanup(baseline.unlink)
        return baseline

    def test_only_changes_across_existing_and_new_files(self):
        a, b = self.root / "A.md", self.root / "규칙 문서.md"
        a.write_text("## A\n1. Keep me\n2. Remove me\n3. Revise this\n")
        before = self.before(a, b)
        a.write_text("## A\n1. Revised\n   rule\n2. Keep me\n")
        b.write_text("- 새 규칙\n")
        count, picked = sample(before)
        self.assertEqual(count, 2)
        self.assertEqual(picked[0], (str(a), 2, "A", "Revised rule"))
        self.assertEqual(picked[1].text, "새 규칙")

    def test_no_changes_and_repeated_rules(self):
        path = self.root / "rules.md"
        path.write_text("- Original\n")
        before = self.before(path)
        self.assertEqual(sample(before), (0, []))
        path.write_text("- Original\n- Original\n")
        self.assertEqual(sample(before)[1][0].line, 2)

    def test_cap_applies_once_across_files_and_symlinks(self):
        files = [self.root / f"{i}.md" for i in range(2)]
        alias = self.root / "alias.md"
        alias.symlink_to(files[0])
        before = self.before(*files, alias)
        for n in (5, 6, 40):
            for path in files:
                path.write_text("".join(f"- Rule {i}\n" for i in range(n)))
            count, selected = sample(before)
            self.assertEqual(count, n * 2)
            self.assertEqual(len(selected), 10)
            self.assertEqual(len(set(selected)), 10)
            self.assertEqual(sample(before)[1], selected)

    def test_ignore_metadata_headings_and_code(self):
        p = self.root / "rules.md"
        p.write_text("---\nname: demo\n---\n# Title\n```md\n- Example\n```\n"
                     "First\nparagraph.\n\n~~~\n- Example\n~~~\n- Last\n")
        self.assertEqual([r.text for r in rules(p)], ["First paragraph.", "Last"])
