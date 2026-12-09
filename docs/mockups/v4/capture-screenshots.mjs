import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));

const jobs = [
  ['direction-stage-noir.html', 1440, 'stage-noir-desktop.png'],
  ['direction-stage-noir.html', 390, 'stage-noir-mobile.png'],
  ['direction-gulf-studio.html', 1440, 'gulf-studio-desktop.png'],
  ['direction-gulf-studio.html', 390, 'gulf-studio-mobile.png'],
];

const browser = await chromium.launch();
for (const [file, width, out] of jobs) {
  const page = await browser.newPage();
  await page.setViewportSize({ width, height: width === 390 ? 844 : 900 });
  await page.goto(`file://${path.join(dir, file)}`, { waitUntil: 'networkidle' });
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
  if (overflow) console.warn(`Horizontal overflow on ${out}`);
  await page.screenshot({ path: path.join(dir, out), fullPage: true });
  await page.close();
  console.log('wrote', out);
}
await browser.close();