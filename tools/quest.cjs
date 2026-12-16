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
    await page.goto((process.env.URL || "http://127.0.0.1:3000/") + "?debug=1");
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
