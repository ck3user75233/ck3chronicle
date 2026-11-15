/** Inspect exported reports in an isolated local Chromium browser.
 * No web server, network connection, production browser profile or database use.
 * Node built-ins only; Chromium's DevTools pipe drives real navigation/clicks.
 */
import {spawn} from 'node:child_process';
import {mkdir, readFile, writeFile} from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {setTimeout as delay} from 'node:timers/promises';
import assert from 'node:assert/strict';

const [browser, bundleArg, outputArg, mode] = process.argv.slice(2);
if (!browser || !bundleArg || !outputArg) {
  throw new Error('Usage: node tools/check_reporting_browser.mjs BROWSER_EXE REVIEW_BUNDLE OUTPUT_DIRECTORY');
}
const bundle = path.resolve(bundleArg), output = path.resolve(outputArg);
await mkdir(output, {recursive: true});
const child = spawn(browser, ['--headless', '--no-sandbox', '--disable-gpu',
  '--no-first-run', '--no-default-browser-check', '--disable-background-networking',
  '--disable-extensions', '--remote-debugging-pipe', '--user-data-dir=' + path.join(output, 'profile')],
  {stdio: ['ignore', 'pipe', 'pipe', 'pipe', 'pipe'], windowsHide: true});
let next = 0, buffer = '', stderr = '', sessionId;
const pending = new Map();
child.stderr.on('data', chunk => { stderr += chunk; });
child.stdio[4].on('data', chunk => {
  buffer += chunk;
  let end;
  while ((end = buffer.indexOf('\0')) >= 0) {
    const message = JSON.parse(buffer.slice(0, end));
    buffer = buffer.slice(end + 1);
    if (pending.has(message.id)) {
      const {resolve, reject, timer} = pending.get(message.id);
      clearTimeout(timer);
      pending.delete(message.id);
      if (message.error) reject(new Error(JSON.stringify(message.error)));
      else resolve(message.result);
    }
  }
});
function command(method, params = {}, session = sessionId) {
  const id = ++next;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      pending.delete(id);
      reject(new Error('DevTools timeout: ' + method));
    }, 20000);
    pending.set(id, {resolve, reject, timer});
    child.stdio[3].write(JSON.stringify({id, method, params, ...(session ? {sessionId: session} : {})}) + '\0');
  });
}
async function evaluate(expression) {
  const value = await command('Runtime.evaluate', {expression, returnByValue: true, awaitPromise: true});
  if (value.exceptionDetails) throw new Error(JSON.stringify(value.exceptionDetails));
  return value.result.value;
}
async function waitFor(expression) {
  for (let attempt = 0; attempt < 80; attempt++) {
    if (await evaluate(expression)) return;
    await delay(100);
  }
  throw new Error('Page condition did not become true: ' + expression);
}
async function navigate(file, fragment = '') {
  const url = pathToFileURL(path.join(bundle, file)).href + fragment;
  const result = await command('Page.navigate', {url});
  assert(!result.errorText, result.errorText);
  await waitFor(`location.href === ${JSON.stringify(url)} && document.readyState === 'complete'`);
  await delay(250);
}
async function screenshot(name) {
  await delay(100);
  const result = await command('Page.captureScreenshot', {format: 'png'});
  await writeFile(path.join(output, name + '.png'), Buffer.from(result.data, 'base64'));
  screenshots++;
}
async function click(selector) {
  const point = await evaluate(`(() => {
    const a = document.querySelector(${JSON.stringify(selector)});
    if (!a) throw new Error('Missing link');
    for (let p = a.parentElement; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true;
    a.scrollIntoView({block:'center'});
    const r = a.getClientRects()[0];
    return {x:r.x + Math.min(r.width / 2, 30), y:r.y + r.height / 2, href:a.href};
  })()`);
  await command('Input.dispatchMouseEvent', {type: 'mousePressed', x: point.x, y: point.y, button: 'left', clickCount: 1});
  await command('Input.dispatchMouseEvent', {type: 'mouseReleased', x: point.x, y: point.y, button: 'left', clickCount: 1});
  await waitFor(`location.href === ${JSON.stringify(point.href)} && document.readyState === 'complete'`);
  await delay(250);
  return point.href;
}

const checks=[];let screenshots=0,outcome;
const normalized=s=>[...s].map(c=>{const n=c.codePointAt(0);return n>=0xd800&&n<=0xdfff?'\\u'+n.toString(16):c}).join('').replaceAll('\x15','\\x15').replace(/\r\n?/g,'\n');
try {
 const version=await command('Browser.getVersion',{},null);
 const {targetId}=await command('Target.createTarget',{url:'about:blank'});
 ({sessionId}=await command('Target.attachToTarget',{targetId,flatten:true}));
 await command('Page.enable');await command('Runtime.enable');
 const pages=mode==='single'?['report.html']:['report.html','supplement.html','review-appendix.html'];
 for(const file of pages){
  await command('Emulation.setDeviceMetricsOverride',{width:1600,height:1050,deviceScaleFactor:1,mobile:false});
  await navigate(file);await screenshot(file+'-overview');
  const dom=await evaluate(`({broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).length,ids:[...document.querySelectorAll('[id]')].map(e=>e.id),overflow:document.documentElement.scrollWidth>innerWidth})`);
  assert.equal(dom.broken,0);assert.equal(new Set(dom.ids).size,dom.ids.length);assert.equal(dom.overflow,false);
  if(mode==='single'){
   const review=JSON.parse(await readFile(path.join(bundle,'review-appendix.json'),'utf8'));
   const texts=await evaluate(`[...document.querySelectorAll('pre')].map(p=>p.textContent)`);
   const selected=JSON.parse(await readFile(path.join(bundle,'selected-cases.json'),'utf8'));
   for(const c of Object.values(selected))assert(texts.includes(normalized(c.message)),c.id);
   for(const bodies of Object.values(review))for(const body of bodies)assert(texts.includes(normalized(body.message)),JSON.stringify({expected:normalized(body.message),closest:texts.find(t=>t.includes(body.message.trim().slice(0,30)))}));
   await click('a[href="#native-review"]');await screenshot('native-review');
  }else{
   const data=JSON.parse(await readFile(path.join(bundle,file.replace('.html','.json')),'utf8'));
   if(file==='review-appendix.html'){
    const messages=await evaluate(`[...document.querySelectorAll('details.review-message')].map(e=>({id:e.id,text:e.querySelector('pre.message').textContent}))`);
    assert.equal(messages.length,Object.keys(data.messages).length);
    for(const m of messages)assert.equal(m.text,normalized(data.messages[m.id].message));
   }else{
    const messages=await evaluate(`[...document.querySelectorAll('article.record')].map(e=>({ids:e.dataset.cases.split(' '),text:e.querySelector('pre.message').textContent}))`);
    for(const m of messages){const variant=Object.values(data.variants).find(v=>v.cases.includes(m.ids[0]));assert(variant);assert.equal(m.text,normalized(variant.message));}
    if(file==='report.html'){
     for(const row of [...data.inventory.top_files,...data.inventory.top_syntax_files,...data.inventory.resolution_review]){
      const actual=await evaluate(`Array.from(new Set([...document.getElementById(${JSON.stringify(row.id)}).querySelectorAll('article.record')].flatMap(e=>e.dataset.cases.split(' ')))).sort()`);
      assert.deepEqual(actual,[...(row.whole_file_cases || row.cases)].sort(),row.path);
     }
    }
   }
   const link=await evaluate(`document.querySelector('a[href^="#"]')?.getAttribute('href')`);
   if(link){await click('a[href="'+link+'"]');await screenshot(file+'-detail')}
  }
  await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await evaluate('scrollTo(0,0)');assert.equal(await evaluate('document.documentElement.scrollWidth>innerWidth'),false);
  await screenshot(file+'-mobile');checks.push({file,anchors_unique:true,native_or_record_text_verified:true,viewport_no_overflow:true});
 }
 outcome={status:'passed',browser:version.product,checks,screenshots};
}catch(error){outcome={status:'failed',checks,error:String(error.stack||error)};process.exitCode=1}
finally{
 await writeFile(path.join(output,'browser-verification.json'),JSON.stringify(outcome,null,2));
 try{await command('Browser.close',{},null)}catch{}
 child.kill();
}
console.log(JSON.stringify(outcome,null,2));
