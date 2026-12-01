/**
 * Labels the value type of one cell or each cell in a range.
 *
 * @param {*} value A cell value or a rectangular range of cell values.
 * @return {*} A label or a matching grid of labels.
 * @customfunction
 */
function CELLKIND(value) {
  function label(cell) {
    if (cell === '' || cell == null) return 'blank';
    if (Object.prototype.toString.call(cell) === '[object Date]') return 'date';
    switch (typeof cell) {
      case 'boolean': return 'boolean';
      case 'number': return 'number';
      case 'string': return 'text';
      default: throw new Error('Expected a Google Sheets cell value.');
    }
  }

  return Array.isArray(value) ? value.map(function (row) {
    return row.map(label);
  }) : label(value);
}
