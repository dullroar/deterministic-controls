"""Check that the full test level matches the commands of the hosted workflows.

Run me when: you change `test-levels.toml` or a workflow in `.github/workflows/`.

The test uses the standard library only. It does not import runner code.
It compares the `run:` commands of the workflows with `[levels.full]`
after these known differences:

1. A workflow job sets `PYTHONPATH: src` in `env:`. The level writes it as a
   command prefix, because each command runs alone with `bash -c`.
2. The workflow runs `python3 -m unittest discover -s tests -v`. The level runs
   the same discovery with a buffered report that prints after the suite.
   Logs of the suite would break the runner report otherwise.
3. The workflow writes the report to `$RUNNER_TEMP`. The level writes it to
   `${TMPDIR:-/tmp}`, because `RUNNER_TEMP` exists in hosted CI only.
4. The `secret_guard.py --range` command runs in pull requests only. The level
   lists it in `ci_only`, not in `commands`.
"""

import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS_FILE = ROOT / "test-levels.toml"
WORKFLOW_DIR = ROOT / ".github" / "workflows"

UNITTEST_CMD = "python3 -m unittest discover -s tests -v"
BUFFERED_CMD = (
    'python3 -c "import io,sys,unittest; s=io.StringIO(); '
    "r=unittest.TextTestRunner(stream=s,verbosity=2).run("
    "unittest.defaultTestLoader.discover('tests', pattern='test*.py')); "
    'sys.stdout.write(s.getvalue()); sys.exit(not r.wasSuccessful())"'
)
RUN_RE = re.compile(r"^\s*(?:-\s+)?run:\s+(\S.*?)\s*$")
ENV_RE = re.compile(r"^\s+PYTHONPATH:\s*src\s*$")


def workflow_commands(text):
    """Return the single-line `run:` commands of a workflow, with the known differences applied."""
    prefix = "PYTHONPATH=src " if any(ENV_RE.match(line) for line in text.splitlines()) else ""
    commands = []
    for line in text.splitlines():
        match = RUN_RE.match(line)
        if not match:
            continue
        command = match.group(1)
        if command == UNITTEST_CMD:
            command = BUFFERED_CMD
        command = command.replace("$RUNNER_TEMP", "${TMPDIR:-/tmp}")
        if command.startswith("python3 -m deterministic_controls") or command.startswith("python3 -c"):
            command = prefix + command
        commands.append(command)
    return commands


def level_commands(level):
    return list(level["commands"]) + list(level.get("ci_only", []))


def differences(workflow_cmds, level_cmds):
    """Return (missing from the level, extra in the level)."""
    missing = [c for c in workflow_cmds if c not in level_cmds]
    extra = [c for c in level_cmds if c not in workflow_cmds]
    return missing, extra


def load_level():
    return tomllib.loads(LEVELS_FILE.read_text(encoding="utf-8"))["levels"]["full"]


def all_workflow_commands():
    commands = []
    for path in sorted(WORKFLOW_DIR.glob("*.yml")):
        commands.extend(workflow_commands(path.read_text(encoding="utf-8")))
    return commands


class LevelParityTest(unittest.TestCase):
    def test_level_file_has_the_keys_in_use(self):
        data = tomllib.loads(LEVELS_FILE.read_text(encoding="utf-8"))
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(list(data["levels"]), ["full"])
        self.assertNotIn("escalate", data)
        level = data["levels"]["full"]
        for key in ("commands", "timeout_minutes", "ids", "ci_workflow", "ci_only"):
            self.assertIn(key, level)
        self.assertTrue((WORKFLOW_DIR / level["ci_workflow"]).is_file())
        self.assertGreaterEqual(level["timeout_minutes"], 10)

    def test_ci_only_commands_are_not_in_commands(self):
        level = load_level()
        self.assertFalse(set(level["ci_only"]) & set(level["commands"]))

    def test_full_level_matches_the_workflows(self):
        missing, extra = differences(all_workflow_commands(), level_commands(load_level()))
        self.assertEqual(missing, [], "workflow commands that the level lacks")
        self.assertEqual(extra, [], "level commands that no workflow runs")

    def test_a_changed_workflow_command_is_found(self):
        workflow = list(all_workflow_commands())
        workflow[0] = workflow[0] + " --changed"
        missing, extra = differences(workflow, level_commands(load_level()))
        self.assertEqual(missing, [workflow[0]])
        self.assertEqual(len(extra), 1)

    def test_a_new_workflow_command_is_found(self):
        workflow = all_workflow_commands() + ["python3 scripts/new_check.py"]
        missing, extra = differences(workflow, level_commands(load_level()))
        self.assertEqual(missing, ["python3 scripts/new_check.py"])
        self.assertEqual(extra, [])

    def test_a_removed_workflow_command_is_found(self):
        workflow = all_workflow_commands()
        removed = workflow.pop()
        missing, extra = differences(workflow, level_commands(load_level()))
        self.assertEqual(missing, [])
        self.assertEqual(extra, [removed])

    def test_known_differences_are_applied(self):
        text = "env:\n  PYTHONPATH: src\nsteps:\n  - run: " + UNITTEST_CMD + "\n"
        self.assertEqual(workflow_commands(text), ["PYTHONPATH=src " + BUFFERED_CMD])
        text = '  - run: python3 -m deterministic_controls check --report "$RUNNER_TEMP/c.json"\n'
        self.assertEqual(
            workflow_commands(text),
            ['python3 -m deterministic_controls check --report "${TMPDIR:-/tmp}/c.json"'],
        )


if __name__ == "__main__":
    unittest.main()
