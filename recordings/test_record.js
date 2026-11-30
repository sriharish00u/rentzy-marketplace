const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

async function run() {
  const videoDir = path.join(__dirname, 'videos');
  if (!fs.existsSync(videoDir)) fs.mkdirSync(videoDir, { recursive: true });

  console.log('Launching browser with recording...');
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    recordVideo: { dir: videoDir, size: { width: 1280, height: 720 } },
    viewport: { width: 1280, height: 720 }
  });
  const page = await context.newPage();

  console.log('Navigating to live login page...');
  await page.goto('https://rentzy-marketplace.vercel.app/login.html', { waitUntil: 'networkidle' });
  await page.screenshot({ path: path.join(__dirname, 'screenshots', '01_login_page.png') });
  console.log('Login page loaded successfully!');

  await page.close();
  await context.close();
  await browser.close();
  console.log('Recording completed.');
}

run().catch(err => {
  console.error('Test run failed:', err);
  process.exit(1);
});
