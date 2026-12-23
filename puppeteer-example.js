const browser = await puppeteer.launch();
const page = await browser.newPage();
await page.setContent("<h1>Hi</h1>");
await page.pdf({ path: "out.pdf" });
await browser.close();
