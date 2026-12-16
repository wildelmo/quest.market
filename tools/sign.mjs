// Check the actual geometry sent to the headset, including its coarsest draw.
import { strict as assert } from "node:assert";
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";
const asset = (name) =>
  gunzipSync(
    readFileSync(new URL(`../docs/assets/${name}.gzbin`, import.meta.url)),
  );
const info = JSON.parse(asset("info"));
const city = asset("city");
const { signCell, cells } = info;
assert.ok(Number.isInteger(signCell), "Missing sign draw");
const [low, scale, count, lengths] = cells[signCell];
assert.ok(
  lengths[0] > 0 && lengths.every((n) => n === lengths[0]),
  "Sign changes with distance",
);
const offset = cells
  .slice(0, signCell)
  .reduce(
    (start, [, , n, ranges]) =>
      start + n * 13 + ranges[3] * (n > 65535 ? 4 : 2),
    0,
  );
const index = offset + count * 13;
const size = count > 65535 ? 4 : 2;
const enamel = info.materials.findIndex(
  ([name]) => name === "Clock sign enamel",
);
const rows = [[], [], [], []];
for (let t = 0; t < lengths[0]; t += 3) {
  const ids = [0, 1, 2].map(
    (j) => offset + 13 * city.readUIntLE(index + size * (t + j), size),
  );
  if (city[ids[0] + 9] !== enamel) continue;
  const tri = ids.map((p) =>
    low.map((x, k) => x + scale[k] * city.readUInt16LE(p + 2 * k)),
  );
  const [x, y, z] = tri[0];
  // Exclude clock hands in front of the enamel plane. Project each face
  // onto the horizontal axis of its own sign, in Blender meters.
  const fascia = z < 5;
  const c = Math.cos(0.274),
    s = Math.sin(0.274);
  if (!fascia && Math.abs((6.9 - x) * c + (y + 0.3) * s - 0.716) > 0.002)
    continue;
  const u = tri.map(([x, y]) => (fascia ? y : s * x + c * y));
  const row = fascia ? 3 : z > 9.7 ? 0 : z > 7.6 ? 1 : 2;
  rows[row].push([Math.min(...u), Math.max(...u)]);
}
const words = ["PUBLIC", "MARKET", "CENTER", "FARMERS MARKET"];
for (const [i, spans] of rows.entries()) {
  let end = -Infinity;
  let letters = 0;
  for (const [lo, hi] of spans.sort((a, b) => a[0] - b[0])) {
    if (lo > end + 0.001) letters++;
    end = Math.max(hi, end);
  }
  assert.equal(letters, words[i].replaceAll(" ", "").length, words[i]);
  console.log(words[i], letters, "distinct letters");
}
assert.deepEqual(
  info.labels
    .filter((t) => t[4] === "Clock sign ink")
    .map((t) => Number(t[0]))
    .sort((a, b) => a - b),
  Array.from({ length: 12 }, (_, i) => i + 1),
);
console.log("Clock numbers and all four detail levels OK");
