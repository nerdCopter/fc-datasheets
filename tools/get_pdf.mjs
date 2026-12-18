// Download PDFs through headless Chromium (Playwright). Usage:
//   node get_pdf.mjs <out-dir> <referer-page-url> "<pdf-url>|<file-name>" ...
// Needs `npm i playwright` and `npx playwright install chromium` in the folder you run it from.
// Saves a file only when the reply is HTTP 200 and starts with %PDF. Prints one status line per URL.
// A vendor page that fails to load (timeout) is harmless: the PDF request still runs with the same cookies.
import { chromium } from 'playwright';
import fs from 'fs';
const [out, ref, ...urls] = process.argv.slice(2);
const b = await chromium.launch();
const ctx = await b.newContext({userAgent:'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/150 Safari/537.36'});
const p = await ctx.newPage();
await p.goto(ref,{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>console.log('ref',e.message));
for (const u of urls){ const [url,name]=u.split('|');
  const r = await ctx.request.get(url,{timeout:120000}); const buf = await r.body();
  console.log(name, r.status(), buf.length, buf.slice(0,4).toString());
  if (r.status()==200 && buf.slice(0,4).toString()=='%PDF') fs.writeFileSync(out+'/'+name,buf);
}
await b.close();
