import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { strict as assert } from "node:assert";
import { places, street, move, ground, spawn } from "../docs/navigation.js";
const b = gunzipSync(
  readFileSync(new URL("../docs/assets/walk.gzbin", import.meta.url)),
);
const grid = new Int16Array(b.buffer, b.byteOffset, b.length / 2);
assert.equal(grid.length, 2 * 690 * 1100);
for (let j = 0; j < places.length; j++)
  console.log(places[j].title, spawn(grid, j));
function follow(start, pts) {
  const st = spawn(grid, start);
  for (const [x, y] of pts)
    if (!move(grid, st, x - st.x, y - st.y, false)) {
      console.log("Blocked at", st, "towards", x, y);
      return false;
    }
  console.log("Arrived", st);
  return true;
}
const main = follow(1, [
  [17.82, 0.55],
  [13.8, 0.71],
  [9.63, 1.12],
  [6.39, 1.77],
  [3.78, 1.533],
  [1.62, 0.25],
  [0.85, -0.14],
  [0.25, 0.73],
  [0, 3.14],
  [0, 39.7],
]);
const post = follow(
  3,
  [
    [10, -5.972],
    [6.14, -6.292],
    [2.013, -6.362],
    [-0.442, -6.479],
    [-2.665, -7.458],
    [-3.245, -10.32],
    [-3.245, -25.23],
  ].map((p) => street(...p)),
);
const steps = follow(
  3,
  [
    [9.38, -4.16],
    [8.62, -2.62],
    [7.855, -2.616],
    [5.05, -2.88],
    [2.07, -3.578],
    [1.171, -3.32],
    [1.171, -5.42],
    [1.171, -3.32],
    [1.61, -1.372],
  ].map((p) => street(...p)),
);
const top = follow(
  3,
  [
    [24, -5.5],
    [32.36, -5.48],
    [35.67, -5.386],
    [35, 3.6],
    [34.82, 11.55],
    [21.63, 10.8],
    [18.85, 14.25],
  ].map((p) => street(...p)),
);
// A wall now encloses the area beneath the top step. Test the open span
// behind the theater sign from both levels of the walk.
const landing = street(2.07, -3.578);
assert.equal(ground(grid, ...landing, 0), 0);
assert.equal(ground(grid, ...landing, -4.1), null);
const bridge = street(1.171, -5.42);
const deck = ground(grid, ...bridge, 0);
const lane = ground(grid, ...bridge, -4.25);
assert.equal(deck, 0);
assert.ok(lane !== null && deck - lane > 4);
assert.ok(follow(4, [bridge, street(-2.95, -8.46), street(-3.94, -14.63)]));
assert.equal(ground(grid, -2.56, 5, 0), null);
assert.ok(main && post && steps && top);

// From the fish counter cross the bridge, turn east and leave on First.
// Follow without wall sliding to catch a blocked entrance or aisle.
const elbow = [
  [-3.133, -1.327],
  [-1.019, -2.922],
  [-0.115, -6.421],
  [-0.115, -9.53],
  [0.531, -12.072],
  [2.753, -13.119],
  [24.513, -13.16],
].map((p) => street(...p));
const exit = [
  [31.271, -13.026],
  [34.087, -12.969],
  [35.106, -10.125],
  [35.6, -5.5],
].map((p) => street(...p));
assert.ok(follow(2, [...elbow, ...exit]));
assert.ok(follow(5, [...elbow.slice().reverse(), places[2].xy]));
assert.ok(follow(5, [street(10.11, -13.14), street(10.11, -18.42)]));
assert.ok(
  follow(3, [
    street(32.28, -5.44),
    ...exit.slice().reverse(),
    ...elbow.slice().reverse(),
  ]),
);
// No teleport into the window counter or through the bridge sill.
assert.equal(ground(grid, ...street(14.2, -11.2), 0), null);
assert.equal(ground(grid, ...street(2.08, -8.105), 0), null);
assert.ok(follow(6, [street(-2.16, -1.46), ...elbow.slice(1), ...exit]));
assert.ok(follow(7, [exit[2], exit[1], exit[0], ...elbow.slice().reverse()]));
