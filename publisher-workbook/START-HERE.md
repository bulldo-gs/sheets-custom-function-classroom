# Publish a student worksheet and a separate answer key

Edit `publisher.yml` to put your course or imprint on both editions. Edit the questions, source values and model answers together in `worksheet.qmd`. Quarto 1.11.9 rendered this example with its bundled Typst engine. It needs no R or Python packages.

In the installed project directory, run:

```sh
quarto render
quarto render --profile instructor
```

The first command makes `student/worksheet.pdf` with a six-cell answer grid and space for written explanations. The second makes `instructor/worksheet.pdf` with solutions. The directories are separate, so one render cannot replace the other. Preview both files and check the author credit before publishing.

For a student download, package **only** `student/worksheet.pdf` and the supplied `COPYING-MIT.txt`. The editable source and the instructor PDF both contain the answers. Keep those with your instructor materials. These are public practice questions. Write your own questions before using them for a graded assessment.

The exercise works on paper. To run its formulas in Google Sheets, install [the matching CELLKIND custom function](https://github.com/bulldo-gs/sheets-custom-function-classroom/blob/main/src/CellKind.gs) in your own blank workbook. The course-publisher release includes original materials under the supplied MIT license. You may adapt and bundle them with a free or paid course. Include the copyright and permission notice when redistributing copies or substantial portions.
