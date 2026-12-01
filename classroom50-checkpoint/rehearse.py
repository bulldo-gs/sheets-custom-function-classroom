"""Rehearse two spreadsheet submissions using local Git repositories only."""

from pathlib import Path
import shutil
import subprocess
import sys


def git(folder, *args):
    return subprocess.check_output(
        ["git", *args], cwd=folder, text=True, stderr=subprocess.PIPE
    ).strip()


def rehearse(folder):
    folder.mkdir(parents=True, exist_ok=False)
    starter = Path(__file__).resolve().parents[1]
    remote, learner, teacher = (folder / name for name in ("class.git", "learner", "teacher"))
    git(folder, "init", "--bare", "--initial-branch=main", str(remote))
    git(folder, "clone", str(remote), str(learner))
    git(learner, "config", "user.name", "Practice Learner")
    git(learner, "config", "user.email", "learner@example.invalid")
    for name in ("src/CellKind.gs", "test/cellkind.test.cjs"):
        target = learner / name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(starter / name, target)
    source = learner / "src/CellKind.gs"
    correct = source.read_text()
    start = "  return Array.isArray(value)"
    if correct.count(start) != 1:
        raise ValueError("The function has changed. Update the practice case before running.")
    # This first attempt flattens one-column ranges when a teacher expects a column.
    source.write_text(correct.replace(start, "  if (Array.isArray(value) && value.every(row => row.length === 1)) return value.map(row => label(row[0]));\n" + start))
    git(learner, "add", "src", "test")
    git(learner, "commit", "-m", "Classify text IDs and numeric cells")
    git(learner, "tag", "cp1")
    git(learner, "push", "origin", "main", "refs/tags/cp1")

    source.write_text(correct)
    git(learner, "commit", "-am", "Preserve the shape of a one-column range")
    for name in ("practice", "final"):
        git(learner, "tag", name)
    git(learner, "push", "origin", "main", "refs/tags/practice", "refs/tags/final")

    git(folder, "clone", str(remote), str(teacher))
    for name in ("cp1", "practice", "final"):
        git(teacher, "checkout", "--detach", name)
        commit = git(teacher, "rev-parse", "--short", "HEAD")
        test = subprocess.run(
            ["node", "--test", "--test-reporter=tap", "test/cellkind.test.cjs"],
            cwd=teacher, text=True, capture_output=True,
        )
        # The checkpoint should lose exactly the range-shape test.
        passed = 2 if name == "cp1" else 3
        if test.returncode != int(name == "cp1") or f"# pass {passed}" not in test.stdout:
            raise RuntimeError(test.stdout + test.stderr)
        print(f"{name:8} {commit}  {passed}/3 local Sheets checks")
    print("Open the teacher checkout to inspect the files at each tag.")
    print(teacher)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 rehearse.py NEW-PRACTICE-DIRECTORY")
    try:
        rehearse(Path(sys.argv[1]).resolve())
    except FileExistsError:
        sys.exit("Choose a new practice directory so both existing copies are preserved.")
