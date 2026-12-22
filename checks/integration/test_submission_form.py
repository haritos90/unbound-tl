"""The issue forms and the paths the pull request check reads."""

import re
import unittest

from test_roots import PROJECT_ROOT as ROOT


class IssueFormTest(unittest.TestCase):
    def test_issue_form_and_workflow_include_note_review_inputs(self):
        form_path = ROOT / ".github/ISSUE_TEMPLATE/submission.yml"
        workflow_path = ROOT / ".github/workflows/pr-check.yml"
        if not form_path.is_file() or not workflow_path.is_file():
            self.skipTest("issue forms and workflows belong to the project repository")
        form = form_path.read_text()
        for expected in ('labels: ["submission"]', "label: Editor export", "label: Export file", "label: Pictures"):
            self.assertIn(expected, form)
        # a playtest report is no submission
        playtest = (form_path.parent / "playtest.yml").read_text()
        self.assertIn('labels: ["playtest"]', playtest)
        for expected in ("label: Language", "label: Version", "label: What was played", "label: Problems found"):
            self.assertIn(expected, playtest)
        detect = re.search(r"grep -E '([^']+)'", workflow_path.read_text()).group(1)
        for path in ("translation/xx/notes/entries.toml", "translation/xx/notes/terms.toml",
                     "translation/xx/research/moves.notes.toml", "translation/xx/rules.toml",
                     "source/notes.toml", "source/graphics.toml"):
            self.assertRegex(path, detect)
        self.assertNotRegex("translation/xx/research/moves.tsv", detect)
