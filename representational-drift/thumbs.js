// Takes one small picture of every step of the talk, for the strip in the control bar.
//   node thumbs.js <address of the built page> <folder for the pictures>
// (build_talk.py runs this at the end of a build.)
const { chromium } = require("playwright");
(async () => {
  const [url, out] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] });
  const page = await browser.newPage({ viewport: { width: 480, height: 316 } });
  await page.addInitScript(() => { try { localStorage.clear(); } catch (e) {} });
  await page.goto(url);
  await page.waitForTimeout(2500);
  const count = await page.evaluate(() => window.talkStops().length);
  for (let k = 0; k < count; k++) {
    const name = await page.evaluate((k) => { window.talkGo(k); const s = window.talkStops()[k]; return s.src + "_" + s.step; }, k);
    await page.waitForTimeout(900);
    const box = await page.locator("#stage").boundingBox();
    await page.screenshot({ path: out + "/" + name + ".jpg", type: "jpeg", quality: 72, clip: box });
  }
  await browser.close();
  console.log("took " + count + " small pictures");
})();
