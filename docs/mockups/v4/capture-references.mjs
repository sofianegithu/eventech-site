import { chromium } from 'playwright';
import path from 'path';
import { fileURLToPath } from 'url';

const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), 'references');
const urls = [
  ['linear-app', 'https://linear.app'],
  ['vercel', 'https://vercel.com'],
  ['stripe', 'https://stripe.com'],
  ['thoughtworks', 'https://www.thoughtworks.com'],
  ['akka', 'https://akka.io'],
  ['elevenlabs', 'https://elevenlabs.io'],
];

const browser = await chromium.launch();
for (const [name, url] of urls) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  try {
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await page.waitForTimeout(2500);
    await page.screenshot({ path: path.join(dir, `${name}-abovefold.png`) });
    console.log('ok', name);
  } catch (e) {
    console.warn('fail', name, e.message);
  }
  await page.close();
}
await browser.close();