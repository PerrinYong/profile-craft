#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

function parseArgs(argv) {
  const result = {
    url: null,
    outDir: 'profile-report',
    timeout: 60000,
  };
  for (let index = 0; index < argv.length; index += 1) {
    const value = argv[index];
    if (value === '--out-dir') result.outDir = argv[++index];
    else if (value === '--timeout') result.timeout = Number(argv[++index]);
    else if (!result.url) result.url = value;
    else throw new Error(`Unexpected argument: ${value}`);
  }
  if (!result.url) {
    throw new Error('Usage: render_profile.mjs URL [--out-dir DIR] [--timeout MS]');
  }
  return result;
}

async function scrollForLazyImages(page) {
  await page.evaluate(async () => {
    const distance = Math.max(window.innerHeight * 0.8, 400);
    for (let y = 0; y < document.body.scrollHeight; y += distance) {
      window.scrollTo(0, y);
      await new Promise((resolve) => setTimeout(resolve, 80));
    }
    window.scrollTo(0, 0);
    const root = document.querySelector('article.markdown-body') || document.querySelector('main') || document.body;
    const images = [...root.querySelectorAll('img')];
    await Promise.all(
      images.map((img) => {
        if (img.complete && img.naturalWidth > 0) return Promise.resolve();
        return new Promise((resolve) => {
          const timer = setTimeout(resolve, 8000);
          const done = () => {
            clearTimeout(timer);
            resolve();
          };
          img.addEventListener('load', done, { once: true });
          img.addEventListener('error', done, { once: true });
        });
      }),
    );
  });
}

async function inspect(page) {
  return page.evaluate(() => {
    const root = document.querySelector('article.markdown-body') || document.querySelector('main') || document.body;
    const images = [...root.querySelectorAll('img')];
    const headings = [...root.querySelectorAll('h1, h2, h3')].map((node) => ({
      level: Number(node.tagName.slice(1)),
      text: node.textContent.trim().replace(/\s+/g, ' '),
      top: Math.round(node.getBoundingClientRect().top + window.scrollY),
    }));
    const brokenImages = images
      .filter((image) => !image.complete || image.naturalWidth === 0)
      .map((image) => ({ alt: image.alt, src: image.currentSrc || image.src }));
    const keySections = {};
    for (const name of ['Projects', 'Selected work', 'Engineering toolbox', 'What I share']) {
      const heading = headings.find((item) => item.text.toLowerCase() === name.toLowerCase());
      if (heading) keySections[name] = heading.top;
    }
    return {
      title: document.title,
      root: root.tagName,
      pageHeight: Math.round(document.documentElement.scrollHeight),
      rootHeight: Math.round(root.getBoundingClientRect().height),
      horizontalOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
      imageCount: images.length,
      brokenImages,
      headings,
      keySections,
    };
  });
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const cases = [
    { name: 'desktop-dark', width: 1440, height: 1000, colorScheme: 'dark' },
    { name: 'desktop-light', width: 1440, height: 1000, colorScheme: 'light' },
    { name: 'mobile-dark', width: 390, height: 844, colorScheme: 'dark' },
    { name: 'mobile-light', width: 390, height: 844, colorScheme: 'light' },
  ];
  fs.mkdirSync(options.outDir, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const results = [];
  try {
    for (const item of cases) {
      const context = await browser.newContext({
        viewport: { width: item.width, height: item.height },
        colorScheme: item.colorScheme,
        deviceScaleFactor: 1,
      });
      const page = await context.newPage();
      await page.goto(options.url, {
        waitUntil: 'domcontentloaded',
        timeout: options.timeout,
      });
      await page.waitForSelector('article.markdown-body, main', {
        state: 'visible',
        timeout: options.timeout,
      });
      await scrollForLazyImages(page);
      await page.waitForTimeout(300);
      const screenshot = path.join(options.outDir, `${item.name}.png`);
      await page.screenshot({ path: screenshot, fullPage: true });
      const report = await inspect(page);
      results.push({ viewport: item.name, screenshot, ...report });
      await context.close();
    }
  } finally {
    await browser.close();
  }

  const output = {
    url: options.url,
    generatedAt: new Date().toISOString(),
    results,
  };
  const reportPath = path.join(options.outDir, 'report.json');
  fs.writeFileSync(reportPath, `${JSON.stringify(output, null, 2)}\n`, 'utf8');
  process.stdout.write(`${JSON.stringify(output, null, 2)}\n`);

  const failed = results.some(
    (item) => item.horizontalOverflow || item.brokenImages.length > 0,
  );
  process.exitCode = failed ? 1 : 0;
}

main().catch((error) => {
  process.stderr.write(`${error.stack || error.message}\n`);
  process.exitCode = 2;
});
