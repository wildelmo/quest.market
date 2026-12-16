const c = Math.cos((Math.PI * 16) / 180),
  s = Math.sin((Math.PI * 16) / 180);
export const street = (a, b) => [6.45 + c * a + s * b, -4.45 + c * b - s * a];
export const places = [
  {
    title: "Main Arcade",
    cover: "02",
    xy: [0, 7.26],
    yaw: 0.025,
    pitch: -0.015,
    height: 0,
  },
  {
    title: "Pike Street",
    cover: "01",
    xy: street(21.63, 10.8),
    yaw: 1.557,
    pitch: 0.13,
    height: 0,
  },
  {
    title: "Fish Market",
    cover: "03",
    xy: [2.71, -2.66],
    yaw: 1.506,
    pitch: 0.01,
    height: 0,
  },
  {
    title: "Lower Pike",
    cover: "06",
    xy: street(14.66, -5.32),
    yaw: 1.35,
    pitch: 0.09,
    height: -2.4,
  },
  {
    title: "Post Alley",
    cover: "07",
    xy: street(1.09, -6.88),
    yaw: 1.79,
    pitch: 0,
    height: -4.3,
  },
];
export function ground(grid, x, y, previous) {
  const j = 150 + Math.round(x / 0.08),
    k = 550 + Math.round(y / 0.08);
  if (j < 0 || j >= 690 || k < 0 || k >= 1100) return null;
  const p = j + k * 690,
    upper = grid[p] * 0.001,
    lower = grid[p + 759000] * 0.001;
  const z =
    Math.abs(previous - upper) < Math.abs(previous - lower) ? upper : lower;
  return Math.abs(z - previous) > 0.204 ? null : z;
}
export function spawn(grid, id) {
  const {
    xy: [x, y],
    height,
  } = places[id];
  const z = ground(grid, x, y, height);
  if (z == null) throw Error("Start location is outside the walk area");
  return { x, y, z };
}
export function move(grid, base, dx, dy, slide = true) {
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dy) / 0.035));
  dx /= n;
  dy /= n;
  for (let j = 0; j < n; j++) {
    const z = ground(grid, base.x + dx, base.y + dy, base.z);
    if (z !== null) {
      base.x += dx;
      base.y += dy;
      base.z = z;
      continue;
    }
    if (!slide) return false;
    let moved = false;
    for (const [a, b] of [
      [dx, 0],
      [0, dy],
    ]) {
      const h = ground(grid, base.x + a, base.y + b, base.z);
      if (h !== null) {
        base.x += a;
        base.y += b;
        base.z = h;
        moved = true;
      }
    }
    if (!moved) return false;
  }
  return true;
}
export function arc(grid, player, origin, dir) {
  const pts = [],
    state = { ...player };
  for (let j = 0; j <= 42; j++) {
    const t = j * 0.031,
      x = origin.x + dir.x * t * 5.1,
      y = -origin.z - dir.z * t * 5.1,
      h = origin.y + dir.y * t * 5.1 - 4.8 * t * t;
    if (!move(grid, state, x - state.x, y - state.y, false)) return { pts };
    pts.push(x, Math.max(h, state.z + 0.038), -y);
    if (h <= state.z + 0.04) return { pts, target: state };
  }
  return { pts };
}
