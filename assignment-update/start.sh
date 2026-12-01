#!/bin/sh
# Build a two-repository exercise from this starter using fictional local commits.
set -eu
src=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
lab=$(mktemp -d "${TMPDIR:-/tmp}/sheets-assignment.XXXXXXXX")
instructor=$lab/instructor
learner=$lab/learner
git init -q -b main "$instructor"
mkdir "$instructor/src" "$instructor/test"
git -C "$instructor" config user.name 'Example Instructor'
git -C "$instructor" config user.email 'instructor@example.invalid'
source_file=src/CellKind.gs
test_file=test/cellkind.test.cjs
grep -Fq "case 'number': return 'number';" "$src/$source_file"
grep -Fq "classify('0017'), 'text'" "$src/$test_file"
sed "s/case 'number': return 'number';/case 'number': return 'unfinished';/" "$src/$source_file" > "$instructor/$source_file"
sed "s/classify('0017'), 'text'/classify('0017'), 'number'/" "$src/$test_file" > "$instructor/$test_file"
git -C "$instructor" add src test
git -C "$instructor" commit -qm 'Start the number-label assignment'
git clone -q --no-hardlinks "$instructor" "$learner"
git -C "$learner" config user.name 'Example Learner'
git -C "$learner" config user.email 'learner@example.invalid'
sed "s/case 'number': return 'number';/case 'number': return typeof cell;/" "$src/$source_file" > "$learner/$source_file"
git -C "$learner" commit -qam 'Complete my number-label function'
git -C "$learner" switch -qc local-test-edit
sed "s/classify('0017'), 'text'/classify('0017'), 'identifier'/" "$src/$test_file" > "$learner/$test_file"
git -C "$learner" commit -qam 'Try a separate identifier label in my local test'
git -C "$learner" switch -q main
cp "$src/$test_file" "$instructor/$test_file"
git -C "$instructor" commit -qam 'Correct the test for the text identifier 0017'
printf '%s\n' "$lab"
