# Grade a Sheets custom function in Jupyter

A student can correctly distinguish the text ID `"0017"` from numeric zero and still flatten a spreadsheet range. This formative assignment gives two points for handling individual cells and three for returning a two-dimensional array with every label in its original position. It uses the same JavaScript function as the [Sheets classroom starter](https://github.com/bulldo-gs/sheets-custom-function-classroom/blob/nbgrader-cell-types-v1/src/CellKind.gs).

[Download the learner notebook](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/download/nbgrader-cell-types-v1/cell-types.ipynb) or [download the instructor course](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/download/nbgrader-cell-types-v1/cell-types-instructor.zip). The instructor version includes the original answer, additional checks and the MIT notice. This public exercise is designed for practice. Create your own private cases for an exam.

## Learners

Open `cell-types.ipynb` in JupyterLab with the **Deno** kernel. Replace the unfinished function body and run the notebook from top to bottom. The first test uses individual values. The second expects a two-row range with one type label per input cell. Return the edited notebook to your instructor with its filename unchanged. It needs no Google account, Sheets file or outside dataset.

## Instructors

Use a Python environment with **nbgrader 0.9.6** and **JupyterLab**, and install **Deno 2**. This kit was exercised with Deno 2.9.6. Run `deno jupyter --install` for the user running nbgrader and check that `jupyter kernelspec list` shows `deno`. Deno currently labels its Jupyter integration unstable.

1. Extract the instructor ZIP into a new course folder, then change to that folder. It contains `nbgrader_config.py` and `source/cell-types/cell-types.ipynb`.
2. Run `nbgrader generate_assignment cell-types`. Give learners only `release/cell-types/cell-types.ipynb`. The generated file has the learner stub and visible examples. It omits the reference implementation and instructor-only cases.
3. To rehearse with a fictional learner, run `nbgrader db student add practice`. Copy a completed assignment to `submitted/practice/cell-types/cell-types.ipynb`.
4. Run `nbgrader autograde cell-types --student practice`, then `nbgrader generate_feedback cell-types --student practice`. Open `feedback/practice/cell-types/cell-types.html` to see the two scores. Use your course’s established isolated grading environment for actual submissions.

| Submission | Individual cells | Rectangular range | Total |
| --- | ---: | ---: | ---: |
| Blank starter | 0/2 | 0/3 | 0/5 |
| Correct scalar labels only | 2/2 | 0/3 | 2/5 |
| Correct labels and two-dimensional shape | 2/2 | 3/3 | 5/5 |

To adapt the exercise, change the examples or scores in the instructor source before generating a new assignment. The two checks use separate grade IDs, so feedback can show which part still needs work. Grades and feedback belong in your course workspace.

[nbgrader assignment guide](https://nbgrader.readthedocs.io/en/stable/user_guide/creating_and_grading_assignments.html) · [Deno for Jupyter](https://docs.deno.com/runtime/reference/cli/jupyter/)
