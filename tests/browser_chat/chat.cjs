const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const assert = require('assert/strict');

(async () => {
  let requests = [];
  let failNext = false;
  const server = http.createServer((req, res) => {
    if (req.method === 'POST' && req.url === '/ask') {
      let body = '';
      req.on('data', chunk => body += chunk);
      req.on('end', () => {
        const payload = JSON.parse(body);
        requests.push(payload);
        if (failNext) { failNext = false; res.writeHead(503); res.end(); return; }
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify(payload.question === 'unknown' ?
          {answer:'The docs do not contain that answer. Please ask in #eng.', citations:[], status:'not_found'} :
          {answer:'Answer <script>unsafe</script>', citations:[{file:'access/a.md', heading:'Access'}], status:'answered'}));
      });
      return;
    }
    res.writeHead(200, {'Content-Type':'text/html'});
    res.end(fs.readFileSync('buddy/index.html'));
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROME_PATH || '/usr/bin/google-chrome', args:['--no-sandbox']});
  try {
    const page = await browser.newPage({viewport:{width:320,height:700}, colorScheme:'light'});
    await page.goto(`http://127.0.0.1:${server.address().port}/`);
    await page.locator('#question').fill('First');
    await page.locator('#question').press('Enter');
    await page.getByText('Answer <script>unsafe</script>', {exact:true}).waitFor();
    assert.equal(await page.locator('script[src="unsafe"]').count(), 0);
    assert.equal(await page.getByText('access/a.md', {exact:false}).count(), 1);
    await page.locator('#question').fill('unknown');
    await page.locator('#question').press('Enter');
    await page.getByText(/ask in #eng/i).waitFor();
    assert.deepEqual(requests.map(x => Object.keys(x)), [['question'],['question']]);
    failNext = true;
    await page.locator('#question').fill('Retry me');
    await page.locator('#question').press('Enter');
    await page.getByRole('button',{name:'Retry'}).click();
    await page.waitForFunction(() => document.querySelectorAll('.message-user').length === 3 && document.querySelectorAll('.message-assistant').length === 3);
    assert.equal(requests.filter(x => x.question === 'Retry me').length, 2);
    await page.getByRole('button',{name:/theme/i}).click();
    assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
    await page.reload();
    assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
    await page.locator('#question').fill('Draft stays');
    await page.getByRole('button',{name:/theme/i}).click();
    assert.equal(await page.locator('#question').inputValue(), 'Draft stays');
    await page.locator('#question').press('Shift+Enter');
    assert.match(await page.locator('#question').inputValue(), /\n/);
    for (const width of [320,768,1440]) {
      await page.setViewportSize({width,height:800});
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    }
    await page.evaluate(() => { document.body.style.zoom = '2'; });
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.evaluate(() => { document.body.style.zoom = ''; localStorage.setItem('buddy-theme', 'invalid'); });
    await page.emulateMedia({colorScheme:'light', reducedMotion:'reduce'});
    await page.reload();
    assert.equal(await page.locator('html').getAttribute('data-theme'), 'light');
    assert.equal(await page.getByRole('button',{name:/send question/i}).count(), 1);
    await page.locator('#question').focus();
    assert.equal(await page.evaluate(() => document.activeElement.id), 'question');
    const blocked = await browser.newPage({colorScheme:'dark'});
    await blocked.addInitScript(() => { Object.defineProperty(window, 'localStorage', {get() { throw new Error('blocked'); }}); });
    await blocked.goto(`http://127.0.0.1:${server.address().port}/`);
    assert.equal(await blocked.locator('html').getAttribute('data-theme'), 'dark');
    await blocked.getByRole('button',{name:/theme/i}).click();
    assert.equal(await blocked.locator('html').getAttribute('data-theme'), 'light');
    assert.equal(await blocked.getByRole('status').getAttribute('aria-live'), 'polite');
    await blocked.close();
    console.log('Browser chat checks passed');
  } finally { await browser.close(); await new Promise(resolve => server.close(resolve)); }
})().catch(error => { console.error(error); process.exitCode = 1; });
