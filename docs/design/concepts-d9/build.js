#!/usr/bin/env node
// Draft 9 builder: node build.js [S01 …] writes <file>.html and renders <file>.png (Playwright).
'use strict';
const fs = require('fs'), path = require('path');
const { banner } = require('./lib');
const here = __dirname, dir = path.join(here, 'screens');
const want = process.argv.slice(2).map((s) => s.toLowerCase());
const mods = fs.readdirSync(dir).filter((f) => f.endsWith('.js')).sort().map((f) => require(path.join(dir, f)))
  .filter((m) => !want.length || want.includes(m.id.toLowerCase()));
(async () => {
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  for (const s of mods) {
    const width = s.width || 1356, out = path.join(here, s.file);
    fs.writeFileSync(out + '.html', `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Libreto draft 9 · ${s.id} ${s.title}</title><link rel="stylesheet" href="d9.css"></head><body style="width:${width}px">${banner(s)}${s.html}</body></html>\n`);
    const ctx = await browser.newContext({ viewport: { width, height: 10 }, deviceScaleFactor: Number(process.env.DSF || 2) });
    const page = await ctx.newPage();
    await page.goto('file://' + out + '.html');
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: out + '.png', fullPage: true });
    await ctx.close();
    console.log(s.id, s.file);
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
