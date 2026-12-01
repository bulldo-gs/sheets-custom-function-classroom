const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '..', 'src', 'CellKind.gs'), 'utf8');
const classify = vm.runInNewContext(source + '\nCELLKIND;');

test('a single cell produces a single label', () => {
  assert.equal(classify('0017'), 'text');
  assert.equal(classify(0), 'number');
  assert.equal(classify(false), 'boolean');
  assert.equal(classify(''), 'blank');
  assert.equal(classify(new Date('2026-09-18T00:00:00Z')), 'date');
});

test('a range retains its rows and columns', () => {
  const cases = [['0017', 0, ''], [false, new Date('2026-09-18T00:00:00Z'), 'Ready']];
  assert.deepEqual(classify(cases), [['text', 'number', 'blank'], ['boolean', 'date', 'text']]);
});

test('a one-column range stays vertical', () => {
  assert.deepEqual(classify([[''], [0], [false]]), [['blank'], ['number'], ['boolean']]);
});
