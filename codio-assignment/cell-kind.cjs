function classifyCell(value) {
  // Replace this starter value with your classification.
  return 'unfinished';
}

function classifyRange(rows) {
  return rows.map(row => row.map(classifyCell));
}

module.exports = { classifyCell, classifyRange };
