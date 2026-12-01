# A Google Sheets custom function classroom starter

Give each learner their own Apps Script project for a question that comes up when importing a spreadsheet: is `0017` still text, and is `0` a number? The custom function in this starter labels each value while keeping the shape of the input.

## Start a class copy

Choose **Use this template → Create a new repository**. Open the generated repository and clone your copy. With Node.js 20 or newer, run this from its root:

```sh
node --test
```

The tests exercise the actual Apps Script source with fictional values. They need no npm installation, network access, or Google account. Each learner can modify their copy independently.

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
