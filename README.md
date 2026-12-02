# A Google Sheets custom function classroom starter

Give each learner their own Apps Script project for a question that comes up when importing a spreadsheet: is `0017` still text, and is `0` a number? The custom function in this starter labels each value while keeping the shape of the input.

Before opening a coding environment, try [Which team gets the certificate?](https://bulldo.gs/demos/certificate-ids/?via=classroom-template). This ten-minute paper or spreadsheet warm-up asks learners to predict which team receives a certificate when IDs `007` and `7` collide. It includes an editable workbook and a teacher answer key.

## Recurso educativo abierto en español

[¿Quién comprobará el próximo envío?](relevo-del-activador/README.md) Resuelve el relevo de un activador de Apps Script. El caso incluye un proyecto editable de eXeLearning, una ficha para docentes y el capítulo en EPUB.

## Practice spreadsheet coordinates offline

[Open the Spanish visual Anki lesson](anki-lectura-visual/README.md) to study three illustrated cards or rehearse updating one after a learner has reviewed it. The teacher register opens in Google Sheets.

[Choose which Spanish prompts also produce reverse Anki cards](anki-direccion-de-estudio/README.md). Import three spreadsheet rows and compare the questions learners see after a teacher clears one cell.

## Start a class copy

Choose **Use this template → Create a new repository**. Open the generated repository and clone your copy. With Node.js 20 or newer, run this from its root:

```sh
node --test
```

The tests exercise the actual Apps Script source with fictional values. They need no npm installation, network access, or Google account. Each learner can modify their copy independently.

## Which amounts enter a visible total?

[Predict three Google Sheets totals](visible-totals/) before and after hiding a row and filtering it out. Learners get a four-line fictional register and teachers get a separate key.

## Rehearse a tagged submission in Classroom 50

[Run a two-checkpoint Sheets exercise](classroom50-checkpoint/README.md). Inspect the learner’s first tagged commit and their later fix in a teacher checkout. The exercise runs locally without a hosted class or GitHub Actions.

## Import one exercise into Codio

If you are moving a spreadsheet lesson from GitHub Classroom, download the [Codio learner assignment](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/download/codio-cell-types-v1/codio-cell-types-learner.zip). The ZIP contains the lesson, an unfinished classifier and four visible practice checks. An instructor can edit all three files.

In your Codio course, open **Edit Assignments**, choose a module, then **Add Assignment → Smart Import → Archive**. Select the learner ZIP, give it a name and click **Create**. In the resulting draft, preview the guide and run `node --test check.cjs` in a Node.js 20+ terminal. The unfinished copy should fail four checks. Publish after reviewing the draft. The supplied checks give learners terminal feedback; course gradebook setup is separate. [Codio’s Smart Import instructions](https://docs.codio.com/instructors/setupcourses/smart-import.html) · [Versioned assignment release](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/tag/codio-cell-types-v1)

## Send a test correction after learners have started

[Rehearse a late assignment correction](assignment-update/README.md) in two local checkouts. Merge a one-line fix for the identifier `0017`, verify that the learner’s function and original commit survive, then see what happens when both sides edit the same expectation.

## Give feedback on a learner’s function

[Open the nbgrader assignment](nbgrader/README.md) to award separate marks for single-cell labels and for preserving the shape of a range. The learner notebook and the editable instructor course are available separately.

## Run it in Google Sheets

1. Open a blank spreadsheet you control. Choose **Extensions → Apps Script**. Copy the contents of [CellKind.gs](src/CellKind.gs) into the script editor and save. Return to your sheet.
2. Fill A1:C2 as shown. Type an apostrophe before 0017 to store the identifier as text. Leave C1 empty. Enter the two formulas including the equals sign.

| | A | B | C |
| --- | --- | --- | --- |
| 1 | `'0017` | `0` | |
| 2 | `=FALSE()` | `=DATE(2026,9,18)` | `Ready` |

3. In E1 enter `=CELLKIND(A1:C2)`. Keep E1:G2 clear for the result. In E4 enter `=CELLKIND(A1)` to compare one cell with a range.

| | E | F | G |
| --- | --- | --- | --- |
| 1 | text | number | blank |
| 2 | boolean | date | text |

E4 shows `text`. Change A1 to the number `17` and the two corresponding labels change to `number`. For a class exercise, change the label `boolean` to `logical` in your generated copy and update the expected labels in the tests.

Google passes a referenced cell as a value and a rectangular range as rows of values. A blank and the result of `=""` both reach this function as an empty string. Dates and times can reach it as JavaScript Date objects. The function cannot see the cell’s address, displayed formatting, or a number’s original leading zeroes. [Google’s custom function guide](https://developers.google.com/apps-script/guides/sheets/functions#arguments)

## Include a worksheet in your own course

The [publisher release](https://github.com/bulldo-gs/sheets-custom-function-classroom/releases/tag/quarto-workbook-v1) includes a student handout with an empty answer grid and writing space, an instructor key, and a Quarto template for both. Change the course credit and the questions in [the publisher source](publisher-workbook/START-HERE.md). You can bundle the original material with a paid or free course under the included MIT license. The student ZIP contains only the handout and license.

## Optional clasp workflow

If you already use Google’s [clasp CLI](https://github.com/google/clasp), link only a script project you control. After creating a blank Sheet and opening its bound Apps Script project, find the **Script ID** under **Project Settings**. In the root of your generated repository, create a local `.clasp.json` with these two fields:

```json
{
  "scriptId": "YOUR_OWN_BOUND_SCRIPT_ID",
  "rootDir": "src"
}
```

Run `clasp show-file-status` before pushing. Only `CellKind.gs` and `appsscript.json` belong in the script project. Use `clasp push` only when the linked project is your own empty classroom project and you are ready to replace its contents. Personal configuration and credentials stay out of Git.

The classroom source and tests use the [MIT license](LICENSE). Maintained by [bulldo.gs](https://bulldo.gs/create-a-custom-function-with-autocomplete-in-google-sheets/).

## Teach the lesson on your own Hugo site

The Hugo module lets a course publisher use the same Sheets exercise on multiple pages. Each page supplies its own example, range and optional answer. Learners download the function and its MIT license from the publisher’s site.

In a Hugo project using the current shortcode layout convention, initialize a module if the project does not have one. Then add the following to `hugo.toml`:

```toml
[[module.imports]]
  path = "github.com/bulldo-gs/sheets-custom-function-classroom"
  version = "v0.1.0"
```

Put this in a course page, with a blank line around the example:

```markdown
{{< cellkind-lab range="B2:C3" answer="Row 2: text, number. Row 3: blank, boolean." >}}
Format B2 as plain text and enter 0017. Enter 0 in C2, clear B3 and enter the boolean FALSE in C3.
{{< /cellkind-lab >}}
```

Build with `hugo`. The output uses your page titles, template and example. A second page can use another range, different instructions and its own answer. Omit `answer` to leave the check out of the page. To retain a buildable copy of the installed module with your course source, run `hugo mod vendor` before going offline. Keep the bundled MIT notice with the function when redistributing.
