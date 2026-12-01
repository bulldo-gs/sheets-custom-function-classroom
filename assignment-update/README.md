# Deliver a corrected test after a learner has started

A learner has finished the number branch of a Google Sheets custom function. The instructor finds a mistake in the assignment test: the string `'0017'` should be labeled `text`. Can the learner take the correction and keep their own implementation?

From the root of this starter, use Git 2.28+ and Node.js 20+ to prepare two temporary repositories. All commits and remotes in the exercise stay on your computer.

```sh
lab=$(sh assignment-update/start.sh)
cd "$lab/learner"
git log -1 --oneline
node --test
```

The single-cell test expects `number` for `'0017'` and fails. The range and one-column tests pass. The learner’s solution for numeric cells is already committed. Save its revision before taking the instructor change.

```sh
answer=$(git rev-parse HEAD)
git fetch origin
git diff HEAD...origin/main -- test/
git merge --no-ff --no-edit origin/main
node --test
git diff "$answer" HEAD -- src/
git merge-base --is-ancestor "$answer" HEAD && echo "Learner commit retained"
```

The incoming patch changes one expected label. All three tests now pass. The source diff is empty, and Git confirms that the original learner commit is in the merged history. You can see both contributions with `git log --oneline --graph`.

## Try an overlapping edit

The second fictional learner branch started from the same solution, but it also changed that expected label to `identifier`. Compare that local change with the instructor’s correction:

```sh
git switch local-test-edit
git merge origin/main
git status --short
git diff -- test/cellkind.test.cjs
```

Git stops at the competing expectations and marks the test file `UU`. Talk through which label belongs in the assignment. To return to the learner’s pre-merge state, run `git merge --abort`. The previous successful merge is still on `main`. These instructions work inside the generated exercise directory.

## For an existing course

GitHub decommissioned Classroom on August 28, 2026. Existing repositories and organizations remain available. For an assignment with shared Git history, the instructor can send a correction as a commit or pull request for learners to inspect. A copy made with **Use this template** starts with independent history. For that case, share the single correction with `git format-patch -1 --stdout > correction.patch` from the instructor’s correction commit. Learners can inspect the patch and use `git apply --check correction.patch` before applying it and committing it in their own copy. [GitHub’s retirement notice](https://github.blog/changelog/2026-08-27-github-classroom-deprecated/) · [GitHub’s explanation of template history](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)
