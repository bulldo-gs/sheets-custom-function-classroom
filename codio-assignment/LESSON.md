# Is 0017 a code or a quantity?

A sheet from a library contains the shelf code `"0017"` and the stock count `17`. Someone converted both values to numbers during import. The shelf code lost its leading zeros. Write a JavaScript classifier that can check the original values before anyone converts them.

## Inspect the values

| Cell value passed to the function | Expected label |
| --- | --- |
| `"0017"` (text) | `text` |
| `17` (number) | `number` |
| `"0"` (text) | `text` |
| `0` (number) | `number` |
| `""` (empty string) | `blank` |

The sheet might display a numeric value of 17 as **0017** using number formatting. The function receives the underlying number in that case. An imported text identifier with four characters is a different input.

## Make the classifier work

1. Open `cell-kind.cjs`. Edit the body of `classifyCell` to label strings, numbers and the empty string. The supplied `classifyRange` applies your function to every value in a rectangular range.
2. In the terminal, from the folder containing the three files, run `node --test check.cjs` with Node.js 20 or newer. The starter deliberately fails the examples. Read the first failing case, change your function and rerun.
3. When all four checks pass, add one identifier and one quantity of your own to the examples. Explain why converting each cell with `Number` before classifying it would lose information.

A space is a character. Preserve it as text. This exercise uses only strings and finite numbers. All checks run locally with the built-in Node test runner.


<details><summary>Reuse license</summary>

MIT License

Copyright (c) 2026 bulldo.gs

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

</details>
