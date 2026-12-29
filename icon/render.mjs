// Renders the logo SVGs (made by icon/art.py) to the Android app icon and launch screen files in icon/android/res.
// The build copies them into the Android project. Needs Playwright: node icon/render.mjs
// (set CHROME to a Chromium path if Playwright's own browser isn't installed).
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

const icon = path.dirname(new URL(import.meta.url).pathname), res = path.join(icon, 'android', 'res');
const read = f => fs.readFileSync(path.join(icon, f), 'utf8');
const round = read('full.svg').replace(/(<svg[^>]*>)([\s\S]*)<\/svg>/,
  '$1<defs><clipPath id="c"><circle cx="512" cy="512" r="512"/></clipPath></defs><g clip-path="url(#c)">$2</g></svg>');
fs.rmSync(res, { recursive: true, force: true });

const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined });
const page = await browser.newPage();
async function png(svg, file, n) {
  await page.setViewportSize({ width: n, height: n });
  await page.setContent(`<html><body style="margin:0;background:transparent">${svg.replace(/width="\d+" height="\d+"/, `width="${n}" height="${n}"`)}</body></html>`);
  fs.mkdirSync(path.dirname(path.join(res, file)), { recursive: true });
  await page.screenshot({ path: path.join(res, file), omitBackground: true, clip: { x: 0, y: 0, width: n, height: n } });
}
for (const [d, k] of Object.entries({ mdpi: 1, hdpi: 1.5, xhdpi: 2, xxhdpi: 3, xxxhdpi: 4 })) {
  await png(read('badge.svg'), `mipmap-${d}/ic_launcher.png`, 48 * k);          // older Android: rounded square
  await png(round, `mipmap-${d}/ic_launcher_round.png`, 48 * k);                 // older Android: circle
  await png(read('fg.svg'), `mipmap-${d}/ic_launcher_foreground.png`, 108 * k);  // Android 8+: chicken layer
  await png(read('bg.svg'), `mipmap-${d}/ic_launcher_background.png`, 108 * k);  // Android 8+: sky and grass layer
}
await png(read('splash_logo.svg'), 'drawable-xxxhdpi/splash_logo.png', 600);
await browser.close();

const adaptive = `<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
`;
fs.mkdirSync(path.join(res, 'mipmap-anydpi-v26'), { recursive: true });
for (const f of ['ic_launcher.xml', 'ic_launcher_round.xml']) fs.writeFileSync(path.join(res, 'mipmap-anydpi-v26', f), adaptive);
fs.mkdirSync(path.join(res, 'drawable'), { recursive: true });
fs.writeFileSync(path.join(res, 'drawable', 'splash.xml'), `<?xml version="1.0" encoding="utf-8"?>
<!-- Launch screen: light blue sky with the Bulk Mania chicken in the middle -->
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item><shape android:shape="rectangle"><solid android:color="#A8DCF6"/></shape></item>
    <item><bitmap android:gravity="center" android:src="@drawable/splash_logo"/></item>
</layer-list>
`);
console.log('Wrote the icon and launch screen files to', res);
