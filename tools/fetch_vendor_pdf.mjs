#!/usr/bin/env node
// Fetch vendor PDFs through a real Chrome session when curl is refused (st.com, arterychip.com).
// Needs Node 22+ (built-in WebSocket), google-chrome and Xvfb. No npm packages.
//
//   fetch_vendor_pdf.mjs [--hidden] links   <st-documentation-page-url> ...    print the PDF links in the page's server HTML
//   fetch_vendor_pdf.mjs anchors <page-url> [regex]                 print anchors whose href matches (default: download|pdf)
//   fetch_vendor_pdf.mjs get     <origin-page-url> <out-dir> <pdf-url>[|file-name] ...   save PDFs (checks %PDF and %%EOF)
//                                a url without a .pdf name (arterychip.com/file/download/<id>) needs |file-name
//
// Why a headed browser: curl and headless Chrome get HTTP/2 INTERNAL_ERROR from st.com. Default: a Chrome window
// opens on the current DISPLAY (visible). `--hidden` (before the command) runs it on a private virtual display
// instead; use it only when the user allowed a hidden browser, and say so in the reply (the script also prints a notice).
// The "get" origin page must be on the same site as the PDFs (the fetch runs inside that page, with its cookies).
// Environment: CHROME (default google-chrome), XVFB_DISPLAY (with --hidden: display to use, default the first free from :97), TMPDIR (browser profiles are created there; /tmp when that path is too long).
import { spawn } from 'node:child_process';
import { mkdtempSync, readFileSync, existsSync, writeFileSync, appendFileSync, mkdirSync, statSync, openSync, readSync, closeSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const sleep = ms => new Promise(r => setTimeout(r, ms));
const children = [];                                            // every spawned process is stopped when this script ends, also on error
process.on('exit', () => children.forEach(c => { try { c.kill(); } catch {} }));
function freeDisplay() {
  if (process.env.XVFB_DISPLAY) return process.env.XVFB_DISPLAY;
  for (let n = 97; n < 130; n++) if (!existsSync(`/tmp/.X${n}-lock`)) return `:${n}`;
  throw new Error('no free virtual display between :97 and :129');
}

const HIDDEN = process.argv.includes('--hidden');
const argv = process.argv.slice(2).filter(a => a !== '--hidden');

async function launch() {
  const display = HIDDEN ? freeDisplay() : (process.env.DISPLAY || (() => { throw new Error('no DISPLAY for a visible browser; use --hidden only if the user allowed it'); })());
  console.error(HIDDEN ? `NOTICE: HIDDEN browser on private virtual display ${display} (no window is shown)` : `NOTICE: visible browser window on display ${display}`);
  let base = process.env.TMPDIR || tmpdir();
  if (join(base, 'vendor-pdf-chrome-XXXXXX').length > 80) base = '/tmp';   // Chrome's profile socket path must stay under about 100 characters
  const dir = mkdtempSync(join(base, 'vendor-pdf-chrome-'));
  let xvfb = null;
  if (HIDDEN) { xvfb = spawn('Xvfb', [display, '-screen', '0', '1280x900x24'], { stdio: 'ignore' }); children.push(xvfb); await sleep(1500); }
  const chrome = spawn(process.env.CHROME || 'google-chrome',
    ['--no-first-run', '--disable-gpu', '--remote-debugging-port=0', '--disable-blink-features=AutomationControlled',
     `--user-data-dir=${dir}`, '--window-size=1280,900', 'about:blank'],
    { stdio: process.env.DEBUG ? ['ignore', 'ignore', 'inherit'] : 'ignore', env: { ...process.env, DISPLAY: display, TMPDIR: base } });   // Chrome also puts its singleton socket under TMPDIR
  children.push(chrome);
  const portFile = join(dir, 'DevToolsActivePort');
  for (let i = 0; i < 150 && !existsSync(portFile); i++) await sleep(100);
  if (!existsSync(portFile)) throw new Error('Chrome did not start (is Xvfb installed and the display free?)');
  const port = readFileSync(portFile, 'utf8').split('\n')[0];
  const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const handlers = [];
  ws.addEventListener('message', ev => {
    const m = JSON.parse(ev.data);
    handlers.forEach(h => h(m));
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  });
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  const evaluate = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;
  await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable');
  const ua = await evaluate('navigator.userAgent');            // sites refuse the "HeadlessChrome" token
  await send('Network.setUserAgentOverride', { userAgent: String(ua).replace('HeadlessChrome', 'Chrome') });
  return {
    send, evaluate, onEvent: h => handlers.push(h),
    goto: async (url, wait = 9000) => { await send('Page.navigate', { url }); await sleep(wait); },
    close: () => { try { ws.close(); } catch {} chrome.kill(); if (xvfb) xvfb.kill(); },
  };
}

// Server-delivered HTML of a page (the hydrated DOM drops the document lists on ST pages).
async function serverHtml(b, url) {
  const docs = new Map(); const done = new Set();
  b.onEvent(m => {
    if (m.method === 'Network.responseReceived' && m.params.type === 'Document') docs.set(m.params.requestId, m.params.response.url);
    if (m.method === 'Network.loadingFinished') done.add(m.params.requestId);
  });
  await b.goto(url, 12000);
  let html = '';
  for (const [rid, u] of docs) {
    if (!done.has(rid) || u.split('#')[0] !== url.split('#')[0]) continue;
    html = (await b.send('Network.getResponseBody', { requestId: rid })).result?.body || '';
  }
  return html;
}

function pdfOk(file) {                                         // %PDF at the start, %%EOF in the last KB
  const fd = openSync(file, 'r'); const size = statSync(file).size;
  const head = Buffer.alloc(4); readSync(fd, head, 0, 4, 0);
  const tail = Buffer.alloc(Math.min(1024, size)); readSync(fd, tail, 0, tail.length, size - tail.length); closeSync(fd);
  return head.toString() === '%PDF' && tail.toString('latin1').includes('%%EOF');
}

const [cmd, ...args] = argv;
if (!['links', 'anchors', 'get'].includes(cmd)) {
  console.error('usage: fetch_vendor_pdf.mjs links <page-url>... | anchors <page-url> [regex] | get <origin-page-url> <out-dir> <pdf-url>...');
  process.exit(2);
}
let failed = 0;
if (cmd === 'links') {
  for (const u of args) {                                      // fresh browser per page: later pages are refused otherwise
    const b = await launch();
    const html = await serverHtml(b, u);
    const set = new Set([...html.matchAll(/href="(\/resource\/en\/(?:reference_manual|errata_sheet|datasheet|application_note|programming_manual)\/[^"]+\.pdf)"/g)].map(m => new URL(m[1], u).href));
    console.log(`PAGE ${u} | html ${html.length} bytes | links ${set.size}`);
    for (const l of [...set].sort()) console.log('  ' + l);
    b.close(); await sleep(3000);
  }
} else if (cmd === 'anchors') {
  const [u, re = 'download|\\.pdf'] = args;
  const b = await launch(); await b.goto(u);
  const rows = JSON.parse(await b.evaluate(`JSON.stringify([...document.querySelectorAll('a[href]')].map(a=>[a.innerText.trim().replace(/\\s+/g,' ').slice(0,90),a.href]).filter(x=>new RegExp(${JSON.stringify(re)},'i').test(x[1])))`) || '[]');
  console.log(`PAGE ${u} | anchors ${rows.length}`);
  for (const [t, h] of rows) console.log(`  ${t} => ${h}`);
  b.close();
} else {
  const [origin, outDir, ...urls] = args;
  mkdirSync(outDir, { recursive: true });
  const b = await launch(); await b.goto(origin, 8000);
  console.log('origin:', await b.evaluate('document.title'));
  for (const spec of urls) {
    const [url, given] = spec.split('|');
    const name = given || url.split('/').pop().split('?')[0] || 'download.pdf';
    const meta = JSON.parse(await b.evaluate(`(async()=>{try{const r=await fetch(${JSON.stringify(url)},{credentials:'include'});const buf=await r.arrayBuffer();window.__b=new Uint8Array(buf);return JSON.stringify({status:r.status,type:r.headers.get('content-type'),size:buf.byteLength,cd:r.headers.get('content-disposition')});}catch(e){return JSON.stringify({error:String(e)});}})()`) || '{}');
    if (meta.status !== 200 || !/pdf|octet/i.test(meta.type || '')) { console.log(`FAIL ${name} ${JSON.stringify(meta)}`); failed++; continue; }
    const fname = given || (/filename="?([^";]+)"?/i.exec(meta.cd || '') || [])[1] || name;   // explicit name, else Content-Disposition, else the URL's last segment
    const file = join(outDir, fname); writeFileSync(file, Buffer.alloc(0));
    const SLICE = 6 * 1024 * 1024;
    for (let off = 0; off < meta.size; off += SLICE) {
      const part = await b.evaluate(`(()=>{const u=window.__b.subarray(${off},${Math.min(off + SLICE, meta.size)});let s='';for(let i=0;i<u.length;i+=0x8000)s+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(s);})()`);
      appendFileSync(file, Buffer.from(part, 'base64'));
    }
    const ok = pdfOk(file);
    console.log(`${ok ? 'saved' : 'BAD PDF'} ${fname} ${statSync(file).size} bytes`);
    if (!ok) failed++;
    await sleep(2500);
  }
  b.close();
}
process.exit(failed ? 1 : 0);
