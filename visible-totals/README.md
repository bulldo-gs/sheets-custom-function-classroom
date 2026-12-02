# Which amounts enter a reported total?

A fictional work queue contains 12, 30 and 8 units. Your report should show the amount still on screen after you put the 30-unit row aside. Decide which formula fits each way of hiding it.

## Learner exercise

1. Open a blank Google Sheet. Copy the four lines from [the tab-separated register](register.tsv) using GitHub’s **Copy raw file** button, or open the downloaded TSV in a text editor and copy it. Paste into **A1**. In a spreadsheet locale that uses semicolons for function arguments, change the commas in E2 and F2 to semicolons. The totals sit outside the filter range.
2. Read D2, E2 and F2. Predict which values will change if you manually hide row 3. Right-click its row number and select **Hide row**. Record the three totals in order, then click the arrows between rows 2 and 4 to show row 3 again.
3. Select A1:B4 and choose **Data → Create a filter**. Open the filter for **Group**, clear **Hold** and apply. Record the totals. Remove the filter to restore all three entries.
4. Change the 30 to 40 and repeat. Which formula always gives the total you can currently see in these two tests? Which one treats hiding by hand differently from filtering?

The formulas in row 2 are `=SUM(B2:B4)`, `=SUBTOTAL(9,B2:B4)` and `=SUBTOTAL(109,B2:B4)`. If formulas paste as plain text, type those three formulas into D2, E2 and F2 before starting.

[Teacher’s answer key](teacher-key.md) · [How Apps Script hides matching rows](https://bulldo.gs/hide-rows-based-on-a-cell-value-in-google-sheets/?via=classroom_visible_totals) · [Google’s SUBTOTAL reference](https://support.google.com/docs/answer/3093649)
