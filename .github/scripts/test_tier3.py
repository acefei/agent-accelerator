import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import tier3


class ChangedSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Tier 3 test")
        self.git("config", "user.email", "tier3@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        for skill in tier3.SELECTED_SKILLS:
            self.write(f"{skill}/SKILL.md", "original")
        self.write("plugins/accelerator-core/skills/secrets-cli/reference.txt", "remove me")
        self.base = self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def write(self, path, content):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content)

    def commit(self):
        self.git("add", "--all", "--force")
        self.git("commit", "-qm", "test fixture")
        return self.git("rev-parse", "HEAD")

    def test_nested_changes_deletions_and_unselected_skills(self):
        self.write("plugins/accelerator-dev/skills/topcoder/evals/evals.json", "{}")
        self.write("plugins/accelerator-dev/skills/git-commit/SKILL.md", "unselected")
        self.write("plugins/accelerator-core/skills/terse-reply-extra/SKILL.md", "not a prefix match")
        self.write("README.md", "not a skill")
        (self.repo / "plugins/accelerator-core/skills/secrets-cli/reference.txt").unlink()
        (self.repo / "plugins/accelerator-core/skills/herdr-router/SKILL.md").unlink()
        head = self.commit()
        self.assertEqual(tier3.changed_skills(self.repo, self.base, head), [
            "plugins/accelerator-core/skills/secrets-cli",
            "plugins/accelerator-dev/skills/topcoder",
        ])

    def test_uses_pr_merge_base_not_unrelated_main_changes(self):
        self.git("checkout", "-qb", "feature")
        self.write("plugins/accelerator-core/skills/terse-reply/SKILL.md", "feature change")
        head = self.commit()
        self.git("checkout", "-q", "main")
        self.write("plugins/accelerator-dev/skills/topcoder/SKILL.md", "main-only change")
        base = self.commit()
        self.git("checkout", "-q", "feature")
        self.assertEqual(tier3.changed_skills(self.repo, base, head), [
            "plugins/accelerator-core/skills/terse-reply",
        ])

    def test_rename_tests_both_surviving_skills(self):
        self.git(
            "mv", "plugins/accelerator-core/skills/secrets-cli/reference.txt",
            "plugins/accelerator-core/skills/remote-ssh-ops/reference.txt",
        )
        self.assertEqual(tier3.changed_skills(self.repo, self.base, self.commit()), [
            "plugins/accelerator-core/skills/remote-ssh-ops",
            "plugins/accelerator-core/skills/secrets-cli",
        ])

    def test_no_skill_changes_spend_no_requests(self):
        self.write(".github/workflows/test.yml", "workflow only")
        self.assertEqual(tier3.changed_skills(self.repo, self.base, self.commit()), [])


class ReportAndRunTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.results = Path(self.temp.name)
        self.skill = "plugins/accelerator-core/skills/terse-reply"

    def write_reports(self, skill=None):
        for arm in ("with-skill", "without-skill"):
            path = self.results / Path(skill or self.skill).name / "latest" / "opencode" / arm / "summary.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({
                "execution_status": "succeeded",
                "expected_cases": 1, "scored_cases": 1,
                "expected_attempts": 1, "scored_attempts": 1, "judge_failures": 0,
                "skill_activation": {
                    "status": "activated", "positive_trials": 1, "activated_trials": 1, "unknown_trials": 0,
                },
                "pass_at_k": {
                    "total_cases": 1,
                    "passed_cases": int(arm == "with-skill"),
                    "failed_cases": int(arm == "without-skill"),
                },
                "overall_score": 0.9 if arm == "with-skill" else 0.4,
            }))

    def test_baseline_goal_failure_does_not_fail_the_skill(self):
        self.write_reports()
        self.assertTrue(tier3.report_result(self.results, self.skill)[0])

    def test_missing_incomplete_nonactivation_and_quality_failures(self):
        self.assertFalse(tier3.report_result(self.results, self.skill)[0])
        for arm, field, value in (
            ("without-skill", "scored_attempts", 0),
            ("with-skill", "judge_failures", 1),
            ("with-skill", "skill_activation", {"status": "not_activated"}),
            ("with-skill", "pass_at_k", {"total_cases": 1, "passed_cases": 0, "failed_cases": 1}),
        ):
            with self.subTest(arm=arm, field=field):
                self.write_reports()
                path = self.results / Path(self.skill).name / "latest" / "opencode" / arm / "summary.json"
                report = json.loads(path.read_text())
                report[field] = value
                path.write_text(json.dumps(report))
                self.assertFalse(tier3.report_result(self.results, self.skill)[0])

    def test_all_selected_run_once_and_continue_after_failure(self):
        attempted = []

        def evaluate(command, **kwargs):
            if "evaluate" in command:
                skill = command[command.index("evaluate") + 1]
                attempted.append(skill)
                if len(attempted) == 1:
                    return subprocess.CompletedProcess(command, 1)
                self.write_reports(skill)
            return subprocess.CompletedProcess(command, 0)

        with patch.object(tier3.subprocess, "run", side_effect=evaluate), \
                patch.dict(os.environ, {"NVIDIA_API_KEY": "test-placeholder", "GITHUB_STEP_SUMMARY": ""}), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(tier3.run_skills(list(tier3.SELECTED_SKILLS), self.results), 1)
        self.assertEqual(attempted, list(tier3.SELECTED_SKILLS))

    def test_invalid_dataset_does_not_start_live_trial(self):
        with patch.object(tier3.subprocess, "run", return_value=subprocess.CompletedProcess([], 1)) as run, \
                patch.dict(os.environ, {"NVIDIA_API_KEY": "test-placeholder", "GITHUB_STEP_SUMMARY": ""}), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(tier3.run_skills([self.skill], self.results), 1)
        self.assertEqual(run.call_count, 1)
        self.assertIn("validate", run.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
