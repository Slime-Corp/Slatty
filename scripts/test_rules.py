"""Tests of rules.py: `python3 -B scripts/test_rules.py`, which `scripts/check.sh docs` runs."""

import unittest

import rules

FILES = ["crates/core/src/cloud/sync.rs", "crates/core/src/db.rs", "docs/debt.md"]
WORDS = {"write_atomic", "MIGRATIONS", "SyncTarget", "db"}
PAGE = """# Saves

Concerns: `crates/core/src/cloud`,
`crates/core/src/db.rs`

- **Staged.** Written through `fsutil::write_atomic`, never by dates; see `docs/debt.md`.

## Not built yet

- **The bench** calls `cut_power()` from `crates/bench`, before Stage 8.
"""


class Check(unittest.TestCase):
    def faults(self, page):
        return rules.faults(page, FILES, WORDS)

    def refused(self, page, fault):
        self.assertTrue(any(fault in f for f in self.faults(page)), self.faults(page))

    def test_a_page_whose_citations_exist_passes(self):
        self.assertEqual(self.faults(PAGE), [])

    def test_a_page_of_another_form_is_refused(self):
        self.refused(PAGE.replace("# Saves", "Saves", 1), "title")
        self.refused(PAGE.replace("Concerns:", "About:"), "Concerns")
        self.refused(PAGE.replace("- **", "- "), "no rule")
        self.refused(PAGE + "word " * rules.MOST_WORDS, "words")

    def test_what_is_gone_is_refused(self):
        self.refused(PAGE.replace("src/cloud`", "src/clouds`"), "crates/core/src/clouds")
        self.refused(PAGE.replace("`crates/core/src/db.rs`", "`SECURITY.md`"), "SECURITY.md")
        self.refused(PAGE.replace("docs/debt.md", "docs/gone.md"), "docs/gone.md")
        self.refused(PAGE.replace("write_atomic", "write_whole"), "fsutil::write_whole")
        self.refused(PAGE.replace("`docs/debt.md`", "`MIGRATIONS` and `OLD_STEPS`"), "OLD_STEPS")
        self.refused(PAGE.replace("`docs/debt.md`", "`SyncTarget` and `SyncSource`"), "SyncSource")

    def test_only_what_is_not_built_yet_may_cite_what_is_gone(self):
        self.refused(PAGE + "\n## Tests\n\n- **Fakes.** `gone_fake`.\n", "gone_fake")

    def test_a_link_counts_no_words(self):
        link = "[a](" + "../x/" * rules.MOST_WORDS + ")"
        self.assertEqual(self.faults(PAGE + link), [])


class Find(unittest.TestCase):
    def concerns(self, asked):
        return rules.concerns(PAGE, asked)

    def test_a_file_below_a_folder_named_and_a_folder_above_a_file_named(self):
        self.assertTrue(self.concerns("crates/core/src/cloud/sync.rs"))
        self.assertTrue(self.concerns("crates/core/src/db.rs"))
        self.assertTrue(self.concerns("crates/core"))
        self.assertTrue(self.concerns("."))

    def test_a_name_that_only_begins_alike_is_another(self):
        self.assertFalse(self.concerns("crates/core/src/cloudy.rs"))
        self.assertFalse(self.concerns("crates/core/src/db.rs.old"))

    def test_a_path_only_cited_does_not_concern(self):
        self.assertFalse(self.concerns("docs/debt.md"))


if __name__ == "__main__":
    unittest.main()
