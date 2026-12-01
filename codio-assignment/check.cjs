const assert = require('node:assert/strict');
const test = require('node:test');
const { classifyCell, classifyRange } = require('./cell-kind.cjs');

test('a four-character shelf code keeps its text type', () => {
  assert.equal(classifyCell('0017'), 'text');
  assert.equal(classifyCell('0'), 'text');
});

test('numeric quantities include zero', () => {
  assert.equal(classifyCell(17), 'number');
  assert.equal(classifyCell(0), 'number');
});

test('an empty cell and a single space are distinguishable', () => {
  assert.equal(classifyCell(''), 'blank');
  assert.equal(classifyCell(' '), 'text');
});

test('a two-row range keeps each position', () => {
  assert.deepEqual(
    classifyRange([['0017', 17], [0, '']]),
    [['text', 'number'], ['number', 'blank']],
  );
});
