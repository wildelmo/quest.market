const fs = require("fs"),
  sharp = require("sharp");
const cache = process.env.XR_CACHE || "/tmp/pike-bake",
  to = process.env.XR_ASSETS || "docs/assets";
async function atlas() {
  const meta = JSON.parse(fs.readFileSync(cache + "/meta.json"));
  const pictures = [];
  for (let j = 0; j < meta.images.length; j++) {
    const input = await sharp(cache + "/skin" + j + ".png")
      .resize(448, 448, { fit: "fill" })
      .ensureAlpha()
      .png()
      .toBuffer();
    pictures.push({ input, top: 448 * Math.floor(j / 6), left: (j % 6) * 448 });
  }
  await sharp({
    create: { width: 2688, height: 2688, channels: 4, background: "#00000000" },
  })
    .composite(pictures)
    .webp({ quality: 90, alphaQuality: 88 })
    .toFile(to + "/wardrobe.webp");
  // Texture arrays use one color and one tangent-space normal layer per material.
  for (const [j, name] of [
    "red_brick",
    "red_brick_floor",
    "concrete_tiles",
    "concrete_floor_worn_001",
    "old_planks_02",
    "weathered_brown_planks",
    "rusty_painted_metal",
    "rusty_corrugated_iron",
  ].entries()) {
    for (const [k, ty] of ["diff", "nor_gl"].entries())
      await sharp("assets/tex/" + name + "_" + ty + "_1k.jpg")
        .resize(512)
        .webp({ quality: k === 1 ? 86 : 84 })
        .toFile(to + "/surface" + (2 * j + k) + ".webp");
  }
}
async function covers() {
  for (const id of ["02", "01", "03", "06", "07", "14", "12", "15"])
    await sharp("views/empty/" + id + ".png")
      .webp({ quality: 90 })
      .toFile(to + "/cover" + id + ".webp");
}
(async () => {
  if (!process.argv.includes("--covers")) await atlas();
  await covers();
})();
