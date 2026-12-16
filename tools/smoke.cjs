const { chromium } = require("playwright"),
  assert = require("node:assert/strict");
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
      viewport: { width: 1344, height: 806 },
    });
    const bad = [];
    page.on("pageerror", (e) => {
      bad.push(e.message);
      console.log("Page", e.message);
    });
    page.on("console", (m) => {
      if (m.type() === "error") {
        bad.push(m.text());
        console.log("ERROR", m.text().slice(0, 1400));
      }
    });
    page.on("response", (r) => {
      if (r.status() >= 400) console.log(r.url(), r.status());
    });
    const url = new URL(process.env.URL || "http://127.0.0.1:3000/");
    url.searchParams.set("debug", "1");
    await page.goto(url.href);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: "/tmp/cover.png" });
    await page.click("#vr");
    await page.waitForSelector("#help[open]");
    await page.keyboard.press("Escape");
    await page.setViewportSize({ width: 390, height: 844 });
    await page.screenshot({ path: "/tmp/small.png" });
    await page.setViewportSize({ width: 890, height: 515 });
    await page.click("#walk");
    await page.waitForFunction(
      () =>
        document.querySelector("#launch").hidden ||
        document.querySelector("#status").textContent.includes("Could not"),
      null,
      { timeout: 70000 },
    );
    console.log(await page.innerText("#status"), bad);
    assert.deepEqual(bad, []);
    const stats = () =>
      page.evaluate(() =>
        JSON.parse(document.querySelector("#view").dataset.stats),
      );
    const { places } = await import("../docs/navigation.js");
    assert.equal(await page.locator(".stop").count(), places.length);
    for (const i of places.keys()) {
      if (i) {
        const last = (await stats()).x;
        await page.keyboard.press("Digit" + (i + 1));
        await page.waitForFunction(
          (x) =>
            JSON.parse(document.querySelector("#view").dataset.stats).x !== x,
          last,
        );
      }
      const current = await stats();
      assert.equal(
        current.actors,
        url.searchParams.get("crowd") === "1" ? 104 : 0,
      );
      console.log(i, current);
      await page.screenshot({
        path: "/tmp/scene" + i + ".png",
        timeout: 45000,
      });
    }
    const initial = await stats();
    await page.keyboard.down("w");
    await page.waitForFunction(
      (x) =>
        Math.abs(
          JSON.parse(document.querySelector("#view").dataset.stats).x - x,
        ) > 0.15,
      initial.x,
    );
    await page.keyboard.up("w");
    await page.keyboard.press("Escape");
    await page.waitForSelector("#launch");
    await page.click(".stop:nth-child(2)");
    await page.click("#walk");
    await page.waitForSelector("#launch", { state: "hidden" });
    console.log("Walk and menu OK", await stats());
    assert.deepEqual(bad, []);
  } finally {
    await browser.close();
  }
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
