import argparse
import json
import os
from pathlib import Path
import re
import subprocess


SELECTED_SKILLS = (
    "plugins/accelerator-core/skills/herdr-router",
    "plugins/accelerator-core/skills/remote-ssh-ops",
    "plugins/accelerator-core/skills/secrets-cli",
    "plugins/accelerator-core/skills/terse-reply",
    "plugins/accelerator-dev/skills/topcoder",
)
EVALUATOR = ["uvx", "--from", "skillevaluator[tier3]==1.4.0", "skillevaluator", "tier3"]


def changed_skills(repository: Path, base: str, head: str) -> list[str]:
    if not all(re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", sha) for sha in (base, head)):
        raise ValueError("base and head must be full Git commit hashes")
    paths = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", "-z", f"{base}...{head}", "--", "plugins/"],
        cwd=repository,
    ).split(b"\0")
    return [
        skill
        for skill in SELECTED_SKILLS
        if (repository / skill / "SKILL.md").is_file()
        and any(path.startswith(f"{skill}/".encode()) for path in paths)
    ]


def report_result(results: Path, skill: str) -> tuple[bool, str]:
    reports = {}
    for arm in ("with-skill", "without-skill"):
        path = results / Path(skill).name / "latest" / "opencode" / arm / "summary.json"
        try:
            report = json.loads(path.read_text())
        except (OSError, ValueError) as error:
            return False, f"{arm}: cannot read report: {error}"
        if not isinstance(report, dict) or not (
            report.get("execution_status") == "succeeded"
            and report.get("expected_cases") == report.get("scored_cases") == 1
            and report.get("expected_attempts") == report.get("scored_attempts") == 1
            and report.get("judge_failures") == 0
        ):
            return False, f"{arm}: missing or incomplete trial/judge results"
        reports[arm] = report
    with_skill = reports["with-skill"]
    activation = with_skill.get("skill_activation")
    if not isinstance(activation, dict) or not (
        activation.get("status") == "activated"
        and activation.get("positive_trials") == activation.get("activated_trials") == 1
        and activation.get("unknown_trials") == 0
    ):
        return False, "Expected skill did not activate in the scored trial"
    passed = with_skill.get("pass_at_k")
    if not isinstance(passed, dict) or not (
        passed.get("passed_cases") == passed.get("total_cases") == 1
        and passed.get("failed_cases") == 0
    ):
        return False, "With-skill task failed its required checks"
    return True, (
        f"Activated 1/1; score {with_skill.get('overall_score')}; "
        f"baseline {reports['without-skill'].get('overall_score')}"
    )


def run_skills(skills: list[str], results: Path) -> int:
    if not isinstance(skills, list) or any(skill not in SELECTED_SKILLS for skill in skills):
        raise ValueError("Only selected skill paths may be evaluated")
    if len(skills) != len(set(skills)):
        raise ValueError("Duplicate skill paths would spend NVIDIA requests twice")
    if not skills:
        print("No selected skills changed; no NVIDIA requests made.")
        return 0
    if not os.environ.get("NVIDIA_API_KEY"):
        raise ValueError("NVIDIA_API_KEY is required for live Tier 3 tests")
    results.mkdir(parents=True, exist_ok=True)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as stream:
            stream.write("## Tier 3 smoke tests\n\n| Skill | Result | Detail |\n| --- | --- | --- |\n")
    failed = False
    for skill in skills:
        print(f"::group::{skill}", flush=True)
        validation = subprocess.run([*EVALUATOR, "validate", skill, "--strict"], check=False)
        if validation.returncode:
            passed, detail = False, f"Dataset validation exited {validation.returncode}; no live trial started"
        else:
            command = [
                *EVALUATOR, "evaluate", skill,
                "--agents", "opencode", "--env-mode", "docker",
                "--n-attempts", "1", "--n-concurrent", "1", "--max-cases", "1",
                "--agent-model", "opencode=nvidia/nvidia/nemotron-3-ultra-550b-a55b",
                "--results-dir", str(results),
            ]
            if os.environ.get("GITHUB_REPOSITORY") and os.environ.get("HEAD_SHA"):
                command += [
                    "--evaluated-source-repository", os.environ["GITHUB_REPOSITORY"],
                    "--evaluated-source-revision", os.environ["HEAD_SHA"],
                ]
            evaluation = subprocess.run(command, check=False)
            if evaluation.returncode:
                passed, detail = False, f"Tier 3 evaluator exited {evaluation.returncode}; inspect the retained report"
            else:
                passed, detail = report_result(results, skill)
        print("::endgroup::", flush=True)
        status = "PASS" if passed else "FAIL"
        print(f"{skill}: {status}: {detail}", flush=True)
        if not passed:
            failed = True
            print(f"::error::{skill}: {detail}", flush=True)
        if summary:
            with open(summary, "a") as stream:
                stream.write(f"| `{Path(skill).name}` | {status} | {detail.replace('|', '/')} |\n")
    return int(failed)


def main() -> int:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    select = commands.add_parser("select")
    select.add_argument("base")
    select.add_argument("head")
    run = commands.add_parser("run")
    run.add_argument("skills", type=json.loads)
    run.add_argument("results", type=Path)
    args = parser.parse_args()
    if args.command == "select":
        print(json.dumps(changed_skills(Path.cwd(), args.base, args.head)))
        return 0
    return run_skills(args.skills, args.results)


if __name__ == "__main__":
    raise SystemExit(main())
