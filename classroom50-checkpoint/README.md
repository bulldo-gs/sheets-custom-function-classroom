# Which version of the Sheets assignment did the student submit?

Give learners a two-checkpoint assignment. At the first checkpoint their custom function labels the text ID `0017` correctly but flattens a one-column range. A later commit fixes the range. Predict which version the instructor will see at each tag.

From the starter’s root, run the following with Python 3, Git and Node.js 20 or later. Choose a directory that does not yet exist.

```sh
python3 classroom50-checkpoint/rehearse.py ../practice-checkpoints
```

The exercise creates a local Git remote, a learner checkout and a teacher checkout. It pushes only to that local remote. Each row in the output names the exact commit on which the teacher ran the Sheets tests.

| Ref | What the teacher should see | Local result |
|---|---|---|
| `cp1` | The first attempted solution | 2 of 3 checks pass |
| `practice` | The corrected solution | 3 of 3 checks pass |
| `final` | The same corrected commit as `practice` | 3 of 3 checks pass |

In the teacher checkout, run `git diff cp1 final -- src/CellKind.gs` to see the fix. The learner’s latest commit can pass even though the first checkpoint still fails.

## In Classroom 50

For an **A tagged commit** assignment configured with milestone names `cp1` and `final`, push the literal named tag at the intended commit. For example, from the learner’s assignment repository:

```sh
git tag cp1
git push origin refs/tags/cp1
```

The separate `practice` tag in this exercise does not match either configured milestone. Classroom 50 also recognizes its `submit/*` submission namespace. For a named milestone the grading workflow creates a canonical submission tag and scored GitHub Release tied to the graded commit. Let the workflow publish that Release. The collector checks the publication identity and the uploader of the result asset and can attach a provenance warning to the collected record. A passing local test or a learner-created Release alone cannot establish a collected score.

The rehearsal runs Git and the Sheets checks locally. To check a configured class, inspect its Actions run and the teacher’s collected submission for that commit. [Classroom 50 autograding guide](https://github.com/foundation50/classroom50/blob/7c1a541e6b85253709e6eaa45c742da8e0ee1746/wiki/Autograding-Basics.md) · [Teachers’ checkpoint question](https://github.com/foundation50/classroom50/discussions/1079) · [Original Sheets starter and license](../README.md)
