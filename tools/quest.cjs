const { chromium } = require("playwright"),
  assert = require("node:assert/strict"),
  fs = require("fs"),
  path = require("path");
(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.CHROME || "/usr/bin/chromium",
    headless: true,
    args: [
      "--enable-unsafe-swiftshader",
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--use-angle=swiftshader",
    ],
  });
  try {
    const page = await browser.newPage({
      viewport: { width: 612, height: 354 },
    });
    const errors = [];
    page.on("pageerror", (e) => {
      console.error(e.message);
      errors.push(e.message);
    });
    page.on("console", (m) => {
      if (["error", "warning"].includes(m.type()))
        console.log(m.type(), m.text().slice(0, 380));
    });
    const src =
      process.env.IWER ||
      path.join(path.dirname(require.resolve("iwer")), "../build/iwer.min.js");
    await page.addInitScript({
      content:
        fs.readFileSync(src, "utf8") +
        "\nwindow.device=new IWER.XRDevice(IWER.metaQuest3);device.installRuntime({forceInstall:true});",
    });
    const url = new URL(process.env.URL || "http://127.0.0.1:3000/");
    url.searchParams.set("debug", "1");
    const actorFiles = new Set();
    page.on("request", (request) => {
      const file = new URL(request.url()).pathname.split("/").pop();
      if (["crowd.gzbin", "poses.gzbin", "wardrobe.webp"].includes(file))
        actorFiles.add(file);
    });
    await page.goto(url.href);
    const stats = () =>
      page.evaluate(() =>
        JSON.parse(document.querySelector("#view").dataset.stats),
      );
    await page.waitForSelector("body.xr", { state: "attached" });
    await page.click("#vr");
    await page.waitForFunction(
      () =>
        JSON.parse(document.querySelector("#view").dataset.stats || "{}").vr,
      null,
      { timeout: 60000 },
    );
    console.log("Immersive mode", await stats());
    assert.equal(
      (await stats()).actors,
      url.searchParams.get("crowd") === "1" ? 104 : 0,
    );
    await page.evaluate(() =>
      device.controllers.left.updateAxes("thumbstick", 0, -0.9),
    );
    await page.waitForFunction(
      () => JSON.parse(document.querySelector("#view").dataset.stats).y > 7.35,
    );
    console.log("Walking", await stats());
    await page.evaluate(() => {
      device.controllers.left.updateAxes("thumbstick", 0, 0);
      device.controllers.right.updateAxes("thumbstick", 1, 0);
    });
    await page.waitForFunction(
      () =>
        JSON.parse(document.querySelector("#view").dataset.stats).heading <
        -0.4,
    );
    console.log("Snap turn", await stats());
    await page.evaluate(() => {
      device.controllers.right.updateAxes("thumbstick", 0, 0);
      device.controllers.right.updateButtonValue("a-button", 1);
    });
    await page.waitForFunction(
      () => JSON.parse(document.querySelector("#view").dataset.stats).x > 26,
    );
    console.log("Location changed", await stats());
    await page.evaluate(() => {
      device.controllers.right.updateButtonValue("a-button", 0);
      device.controllers.right.updateButtonValue("trigger", 1);
    });
    await page.waitForFunction(
      () => JSON.parse(document.querySelector("#view").dataset.stats).landing,
    );
    const oldX = (await stats()).x;
    await page.evaluate(() =>
      device.controllers.right.updateButtonValue("trigger", 0),
    );
    await page.waitForFunction(
      (x) =>
        Math.abs(
          JSON.parse(document.querySelector("#view").dataset.stats).x - x,
        ) > 0.35,
      oldX,
    );
    console.log("Teleport", await stats());
    const { places } = await import("../docs/navigation.js");
    // Release A for at least one XR frame between locations.
    for (const place of places.slice(2)) {
      await page.evaluate(() =>
        device.controllers.right.updateButtonValue("a-button", 1),
      );
      await page.waitForFunction(([x, y]) => {
        const stat = JSON.parse(document.querySelector("#view").dataset.stats);
        return Math.hypot(stat.x - x, stat.y - y) < 0.01;
      }, place.xy);
      await page.evaluate(() =>
        device.controllers.right.updateButtonValue("a-button", 0),
      );
      const here = await stats();
      console.log(place.title, here);
      await page.waitForFunction(
        (t) =>
          JSON.parse(document.querySelector("#view").dataset.stats).clock > t,
        here.clock,
      );
    }
    console.log("Actor assets", [...actorFiles]);
    assert.deepEqual(
      [...actorFiles].sort(),
      url.searchParams.get("crowd") === "1"
        ? ["crowd.gzbin", "poses.gzbin", "wardrobe.webp"]
        : [],
    );
    await page.evaluate(() =>
      device.controllers.right.updateButtonValue("b-button", 1),
    );
    await page.waitForSelector("#launch");
    console.log("Exited VR");
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
