import * as T from "./vendor/three.module.min.js";
import { loadMarket } from "./world.js?v=6";
import { places, spawn, ground, move, arc } from "./navigation.js?v=6";
const query = new URLSearchParams(location.search);
const withPeople = query.get("crowd") === "1";
const $ = (id) => document.getElementById(id),
  canvas = $("view"),
  menu = $("launch"),
  ui = $("hud"),
  help = $("help"),
  status = $("status");
let selected = Math.max(
    0,
    places.findIndex((p) => p.slug === query.get("start")),
  ),
  state,
  market,
  promise,
  active = false,
  vr = false,
  renderer,
  readyVR = false,
  frameT = 0,
  clock = 0;
let yaw = 0,
  pitch = 0,
  drag = null,
  stick = [0, 0],
  lastHeading = 0,
  resetHead = false,
  session,
  firstFrame = false;
const keys = new Set(),
  buttons = [],
  controllers = [],
  cache = new Map(),
  scene = new T.Scene(),
  player = new T.Group(),
  camera = new T.PerspectiveCamera(68, 1, 0.045, 210);
const direction = new T.Vector3(),
  origin = new T.Vector3(),
  offset = new T.Vector3(),
  axis = new T.Vector3(0, 1, 0);
player.add(camera);
scene.add(player);
const marker = new T.Mesh(
  new T.RingGeometry(0.135, 0.194, 36),
  new T.MeshBasicMaterial({ color: 0xff6247, side: T.DoubleSide }),
);
marker.rotation.x = -Math.PI / 2;
marker.visible = false;
scene.add(marker);
const points = new T.BufferGeometry();
points.setAttribute(
  "position",
  new T.Float32BufferAttribute(new Float32Array(129), 3),
);
const beam = new T.Line(points, new T.LineBasicMaterial({ color: 0xffcc83 }));
beam.frustumCulled = false;
beam.visible = false;
scene.add(beam);
let aiming = null,
  landing = null;
function choose(id) {
  selected = (id + places.length) % places.length;
  const p = places[selected];
  $("cover").src = "./assets/cover" + p.cover + ".webp?v=6";
  buttons.forEach((b, i) => b.setAttribute("aria-pressed", i === selected));
  if (market) {
    state = spawn(market.grid, selected);
    yaw = p.yaw;
    pitch = p.pitch;
    resetHead = true;
    landing = null;
    aiming = null;
    lastHeading = yaw;
  }
}
places.forEach((p, id) => {
  const el = document.createElement("button");
  el.className = "stop";
  el.innerHTML =
    '<img alt="" src="./assets/cover' + p.cover + '.webp?v=6">' + p.title;
  el.onclick = () => choose(id);
  buttons.push(el);
  $("stops").appendChild(el);
});
choose(selected);
if (selected)
  buttons[selected].scrollIntoView({ block: "nearest", inline: "center" });
function controls(message = "") {
  $("helptitle").textContent = message ? "Enter VR" : "Controls";
  $("capability").textContent = message;
  if (!help.open) help.showModal();
}
$("controls").onclick = $("hints").onclick = () => controls();
help.addEventListener("click", (e) => {
  if (e.target === help) {
    const b = help.getBoundingClientRect();
    if (
      e.clientX < b.left ||
      e.clientX > b.right ||
      e.clientY < b.top ||
      e.clientY > b.bottom
    )
      help.close();
  }
});
$("wide").onclick = async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  } catch {
    $("wide").hidden = true;
  }
};
if (!document.fullscreenEnabled) $("wide").hidden = true;
function resize() {
  if (vr || !renderer || renderer.xr.isPresenting) return;
  camera.aspect = innerWidth / innerHeight;
  camera.fov = innerWidth < innerHeight ? 78 : 67;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(
    Math.min(
      devicePixelRatio,
      Math.sqrt(1730000 / (innerWidth * innerHeight)),
      1.6,
    ),
  );
  renderer.setSize(innerWidth, innerHeight, false);
}
window.addEventListener("resize", resize);
function cancelInput() {
  drag = null;
  keys.clear();
  stick = [0, 0];
  $("stick").firstElementChild.style.transform = "";
  aiming = null;
  landing = null;
  marker.visible = beam.visible = false;
}
function home() {
  if (vr) {
    session?.end().catch(() => {});
    return;
  }
  active = false;
  cancelInput();
  ui.hidden = true;
  menu.hidden = false;
  status.textContent = "";
  if (renderer) renderer.setAnimationLoop(null);
  choose(selected);
}
$("back").onclick = home;
window.addEventListener("blur", cancelInput);
help.addEventListener("close", cancelInput);
addEventListener("keydown", (e) => {
  if (!active || vr || help.open) return;
  if (e.code === "Escape") {
    home();
    return;
  }
  if (/^Digit[1-9]$/.test(e.code)) {
    const id = Number(e.code.slice(-1)) - 1;
    if (id < places.length) choose(id);
  }
  if (e.code === "KeyH") controls();
  if (e.code.startsWith("Arrow")) e.preventDefault();
  keys.add(e.code);
});
addEventListener("keyup", (e) => keys.delete(e.code));
canvas.onpointerdown = (e) => {
  if (!active || vr) return;
  canvas.setPointerCapture(e.pointerId);
  drag = { id: e.pointerId, x: e.clientX, y: e.clientY };
};
canvas.onpointermove = (e) => {
  if (e.pointerId !== drag?.id) return;
  yaw -= (e.clientX - drag.x) * 0.004;
  pitch = T.MathUtils.clamp(pitch - (e.clientY - drag.y) * 0.004, -1.41, 1.41);
  drag.x = e.clientX;
  drag.y = e.clientY;
};
canvas.onlostpointercapture = () => (drag = null);
const pad = $("stick");
function padMove(e) {
  const box = pad.getBoundingClientRect(),
    x = e.clientX - box.x - 54,
    y = e.clientY - box.y - 54,
    r = Math.max(39, Math.hypot(x, y));
  stick = [x / r, -y / r];
  pad.firstElementChild.style.transform =
    "translate(" + (x / r) * 34 + "px," + (y / r) * 34 + "px)";
}
pad.onpointerdown = (e) => {
  pad.setPointerCapture(e.pointerId);
  padMove(e);
};
pad.onpointermove = (e) => {
  if (pad.hasPointerCapture(e.pointerId)) padMove(e);
};
pad.onlostpointercapture = () => {
  stick = [0, 0];
  pad.firstElementChild.style.transform = "";
};
function buttonState(source, idx) {
  let b = cache.get(source);
  if (!b) {
    b = {};
    cache.set(source, b);
  }
  const down = source.gamepad.buttons[idx]?.pressed,
    pressed = !b[idx] && down;
  b[idx] = down;
  return pressed;
}
const dead = (x) => (Math.abs(x) < 0.17 ? 0 : (x - Math.sign(x) * 0.17) / 0.83);
let locked = false;
function locomotion(dt, head) {
  let right = stick[0] + Number(keys.has("KeyD")) - Number(keys.has("KeyA")),
    forward =
      stick[1] +
      Number(keys.has("KeyW") || keys.has("ArrowUp")) -
      Number(keys.has("KeyS") || keys.has("ArrowDown"));
  let angle = yaw;
  if (vr) {
    let turn = 0;
    for (const input of session.inputSources) {
      const gamepad = input.gamepad;
      if (!gamepad) continue;
      const axes = gamepad.axes;
      const dx = axes.at(-2) || 0,
        dy = axes.at(-1) || 0;
      if (input.handedness === "left") {
        right = dead(dx);
        forward = -dead(dy);
        if (buttonState(input, 4)) choose(selected - 1);
      }
      if (input.handedness === "right") {
        turn = dx;
        if (buttonState(input, 4)) choose(selected + 1);
        if (buttonState(input, 5)) home();
      }
    }
    if (Math.abs(turn) > 0.68 && !locked) {
      yaw -= (Math.sign(turn) * Math.PI) / 6;
      locked = true;
    }
    if (Math.abs(turn) < 0.32) locked = false;
    const q = head?.transform.orientation;
    if (q) {
      direction.set(0, 0, -1).applyQuaternion(q);
      if (Math.hypot(direction.x, direction.z) > 0.1)
        lastHeading = Math.atan2(-direction.x, -direction.z);
    }
    angle = yaw + lastHeading;
  } else {
    yaw +=
      (Number(keys.has("ArrowLeft")) - Number(keys.has("ArrowRight"))) *
      dt *
      1.92;
    angle = yaw;
  }
  const speed =
    ((vr ? 1.47 : keys.has("ShiftLeft") ? 3 : 2.08) * dt) /
    Math.max(1, Math.hypot(right, forward));
  const dx = (Math.cos(angle) * right - Math.sin(angle) * forward) * speed;
  const dy = (Math.sin(angle) * right + Math.cos(angle) * forward) * speed;
  if (dx || dy) move(market.grid, state, dx, dy);
}
// Integrate room-scale head displacement independently of thumbstick motion.
// Rotate about the viewer, so snap turns don't swing the head around the play-space origin.
let lastLocal = null;
function updatePlayer(dt, head) {
  if (vr && head) {
    const p = head.transform.position;
    if (lastLocal && !resetHead) {
      offset
        .set(p.x - lastLocal.x, 0, p.z - lastLocal.z)
        .applyAxisAngle(axis, yaw);
      if (offset.length() < 0.6) move(market.grid, state, offset.x, -offset.z);
    }
    lastLocal = { x: p.x, z: p.z };
  }
  if (!help.open) locomotion(dt, head);
  if (resetHead && vr && head) yaw = places[selected].yaw - lastHeading;
  player.rotation.y = yaw;
  offset.set(0, 0, 0);
  if (vr && head) {
    const p = head.transform.position;
    offset.set(p.x, 0, p.z).applyAxisAngle(axis, yaw);
  }
  player.position.set(
    state.x - offset.x,
    resetHead ? state.z : T.MathUtils.damp(player.position.y, state.z, 16, dt),
    -state.y - offset.z,
  );
  resetHead = false;
  if (!vr) {
    camera.position.set(0, 1.645, 0);
    camera.rotation.set(pitch, 0, 0);
  }
  player.updateMatrixWorld(true);
  if (aiming && vr) {
    aiming.getWorldPosition(origin);
    direction.set(0, 0, -1).transformDirection(aiming.matrixWorld);
    const { pts, target } = arc(market.grid, state, origin, direction);
    landing = target;
    points.attributes.position.array.set(pts);
    points.attributes.position.needsUpdate = true;
    points.setDrawRange(0, pts.length / 3);
    beam.visible = pts.length > 3;
    marker.visible = !!landing;
    beam.material.color.set(target ? 0xffe1ad : 0xff4036);
    if (target) marker.position.set(target.x, target.z + 0.04, -target.y);
  } else {
    marker.visible = beam.visible = false;
  }
}
function loop(time, frame) {
  if (!active) return;
  const dt = Math.max(0, Math.min(0.072, (time - frameT) / 1000));
  frameT = time;
  clock += dt;
  const pose =
    vr && frame ? frame.getViewerPose(renderer.xr.getReferenceSpace()) : null;
  if (vr && !pose) return;
  updatePlayer(dt, pose);
  market.update(state.x, state.y, vr, clock);
  renderer.render(scene, camera);
  if (firstFrame) {
    firstFrame = false;
    menu.hidden = true;
    ui.hidden = vr;
    status.textContent = "";
    if (!vr) {
      canvas.focus();
      $("guide").style.opacity = 1;
      setTimeout(() => ($("guide").style.opacity = 0), 5500);
    }
  }
  // Statistics are also useful when testing a real headset without a connected console.
  if (query.has("debug")) {
    canvas.dataset.stats = JSON.stringify({
      x: state.x,
      y: state.y,
      z: state.z,
      heading: yaw,
      actors: market.actorCount,
      draws: renderer.info.render.calls,
      triangles: renderer.info.render.triangles,
      vr,
      landing: !!landing,
      clock,
    });
  }
}
function addControllers() {
  for (let i = 0; i < 2; i++) {
    const control = renderer.xr.getController(i);
    controllers.push(control);
    player.add(control);
    control.addEventListener("selectstart", () => {
      aiming = control;
      landing = null;
    });
    control.addEventListener("selectend", () => {
      if (aiming !== control) return;
      if (landing) state = { ...landing };
      aiming = landing = null;
    });
    control.addEventListener("disconnected", () => {
      if (aiming === control) aiming = landing = null;
    });
  }
}
async function init() {
  renderer = new T.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: false,
    powerPreference: "high-performance",
  });
  renderer.xr.enabled = true;
  renderer.xr.setReferenceSpaceType("local-floor");
  renderer.xr.setFramebufferScaleFactor(0.8);
  renderer.xr.setFoveation(0.72);
  resize();
  addControllers();
  market = await loadMarket(
    scene,
    (n, total) => {
      if (busy) status.textContent = "Loading the market… " + n + " / " + total;
    },
    withPeople,
  );
  choose(selected);
  market.update(state.x, state.y, false, 0);
  updatePlayer(0);
  // Compile from the actual launch viewpoint while the Cycles cover is still visible.
  if (renderer.extensions.has("KHR_parallel_shader_compile"))
    await renderer.compileAsync(scene, camera);
  renderer.render(scene, camera);
}
function prepare() {
  if (!promise)
    promise = init().catch((err) => {
      console.error(err);
      promise = null;
      throw err;
    });
  return promise;
}
let busy = false;
function toggle(b) {
  busy = b;
  $("walk").disabled = $("vr").disabled = b;
}
function begin() {
  firstFrame = true;
  active = true;
  frameT = performance.now();
  resetHead = true;
  lastLocal = null;
  locked = false;
  renderer.setAnimationLoop(loop);
}
$("walk").onclick = async () => {
  if (busy) return;
  toggle(true);
  status.textContent = "Preparing the market…";
  try {
    await prepare();
    choose(selected);
    begin();
  } catch (err) {
    status.textContent =
      "Could not start 3D. Enable WebGL 2 and reload. " + err.message;
  } finally {
    toggle(false);
  }
};
$("vr").onclick = async () => {
  if (!readyVR) {
    controls(
      !window.isSecureContext
        ? "Open the HTTPS version in Meta Quest Browser."
        : "Open this page directly in Meta Quest Browser, then choose Enter VR. This browser hasn’t reported immersive VR support.",
    );
    return;
  }
  if (busy) return;
  toggle(true);
  try {
    // requestSession stays inside the controller click's transient activation.
    const request = navigator.xr.requestSession("immersive-vr", {
      requiredFeatures: ["local-floor"],
      optionalFeatures: ["bounded-floor"],
    });
    status.textContent = "Connecting to your headset…";
    session = await request;
    session.addEventListener(
      "end",
      () => {
        vr = false;
        cache.clear();
        session = null;
        home();
        requestAnimationFrame(resize);
      },
      { once: true },
    );
    await prepare();
    if (!session) return;
    vr = true;
    choose(selected);
    ui.hidden = true;
    menu.hidden = true;
    await renderer.xr.setSession(session);
    renderer.xr.setFoveation(0.72);
    begin();
  } catch (err) {
    console.error(err);
    if (session) await session.end().catch(() => {});
    vr = false;
    home();
    controls(
      "The headset could not start a VR session. " +
        err.message +
        " Check immersive permissions in Quest Browser and try again.",
    );
  } finally {
    toggle(false);
  }
};
async function detectVR() {
  try {
    readyVR = !!(
      navigator.xr && (await navigator.xr.isSessionSupported("immersive-vr"))
    );
  } catch {
    readyVR = false;
  }
  document.body.classList.toggle("xr", readyVR);
}
navigator.xr?.addEventListener("devicechange", detectVR);
detectVR();
window.addEventListener(
  "load",
  () =>
    prepare().catch(() => {
      status.textContent = "3D loading failed. Choose Start walking to retry.";
    }),
  { once: true },
);
