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
  ].map((p) => street(...p)),
);
const bridge = street(2.07, -3.578);
assert.ok(ground(grid, ...bridge, 0) - ground(grid, ...bridge, -4) > 4);
assert.equal(ground(grid, -2.56, 5, 0), null);
assert.ok(main && post && steps && top);
