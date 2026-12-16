const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const packageDir = __dirname;
const captureDir = process.argv[2] || packageDir;

(async () => {
  fs.mkdirSync(captureDir, { recursive: true });
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_PATH || chromium.executablePath(),
    headless: true,
    args: ['--no-sandbox', '--disable-gpu'],
  });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1100 } });
  await page.goto(pathToFileURL(path.join(packageDir, 'goku-howl.v01.html')).href);
  await page.waitForFunction(() => window.previewReady === true);

  async function playToEnd(speed, timeout) {
    await page.selectOption('#speed', String(speed));
    await page.click('#replay');
    const started = Date.now();
    await page.waitForFunction(() => window.preview.player.time === 4200, null, { timeout });
    const elapsed = Date.now() - started;
    return page.evaluate(() => ({
      time: window.preview.player.time,
      playing: window.preview.player.playing,
      history: [...window.preview.player.history],
      status: document.querySelector('#status').textContent,
    })).then((state) => ({ ...state, elapsed_wall_ms: elapsed }));
  }

  const normal = await playToEnd(1, 6500);
  assert.equal(normal.time, 4200);
  assert.equal(normal.playing, false);
  assert.equal(normal.history.filter((x) => x === 'attack_down').length, 1);
  await page.screenshot({ path: path.join(captureDir, 'browser-normal-dark.png'), fullPage: true });

  const half = await playToEnd(0.5, 11000);
  assert.equal(half.time, 4200);
  assert.equal(half.playing, false);
  assert.equal(half.history.filter((x) => x === 'attack_down').length, 1);

  await page.click('#replay');
  await page.waitForTimeout(180);
  await page.click('#pause');
  const pausedAt = await page.evaluate(() => window.preview.player.time);
  await page.waitForTimeout(220);
  const pausedAfterWait = await page.evaluate(() => window.preview.player.time);
  assert(Math.abs(pausedAfterWait - pausedAt) < 1);

  await page.click('#replay');
  await page.click('#pause');
  await page.locator('#seek').evaluate((el) => {
    el.value = '2500';
    el.dispatchEvent(new Event('input', { bubbles: true }));
  });
  const seek = await page.evaluate(() => ({
    time: window.preview.player.time,
    history: [...window.preview.player.history],
  }));
  assert.equal(seek.time, 2500);
  assert.deepEqual(seek.history, []);

  await page.selectOption('#background', 'light');
  await page.screenshot({ path: path.join(captureDir, 'browser-seek-light.png'), fullPage: true });
  await page.click('#replay');
  await page.click('#pause');
  const replay = await page.evaluate(() => ({
    time: window.preview.player.time,
    history: [...window.preview.player.history],
    background: document.querySelector('#background').value,
  }));
  assert(replay.time < 100);
  assert.deepEqual(replay.history, []);

  const result = {
    chromium_headless: true,
    normal_playback: normal,
    half_speed_playback: half,
    pause_holds_time: true,
    seek_time_ms: seek.time,
    seek_dispatched_events: seek.history.length,
    replay_reset: true,
    dark_background_rendered: true,
    light_background_rendered: true,
    artistic_approval: false,
    engine_tested: false,
  };
  fs.writeFileSync(path.join(packageDir, 'browser-validation.json'), `${JSON.stringify(result, null, 2)}\n`);
  await browser.close();
  console.log(JSON.stringify(result, null, 2));
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
