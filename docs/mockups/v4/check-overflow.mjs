import { chromium } from 'playwright';
import path from 'path';
import { fileURLToPath } from 'url';
const dir = path.dirname(fileURLToPath(import.meta.url));
const browser = await chromium.launch();
const page = await browser.newPage();
await page.setViewportSize({ width: 390, height: 844 });
await page.goto(`file://${path.join(dir, 'direction-gulf-studio.html')}`);
const bad = await page.evaluate(() => {
  const vw = document.documentElement.clientWidth;
  const sw = document.documentElement.scrollWidth;
  const offenders = [...document.querySelectorAll('*')].filter(el => el.getBoundingClientRect().right > vw + 2).map(el => ({
    tag: el.tagName, cls: el.className, right: el.getBoundingClientRect().right, width: el.getBoundingClientRect().width, vw
  })).slice(0, 15);
  return { sw, vw, offenders };
});
console.log(JSON.stringify(bad, null, 2));
await browser.close();