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
try {
 const version=await command('Browser.getVersion',{},null);
 const {targetId}=await command('Target.createTarget',{url:'about:blank'});
 ({sessionId}=await command('Target.attachToTarget',{targetId,flatten:true}));
 await command('Page.enable');await command('Runtime.enable');
 await command('Emulation.setDeviceMetricsOverride',{width:1440,height:1100,deviceScaleFactor:1,mobile:false});
 await navigate('report.html');await screenshot('overview');
 const expected=JSON.parse(await readFile(path.join(bundle,'agent-report.json'),'utf8'));
 const result=await evaluate(`({files:document.querySelectorAll('details.file-bucket').length,uncertain:document.querySelectorAll('details.uncertain').length,broken:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).length,overflow:document.documentElement.scrollWidth>innerWidth})`);
 assert.equal(result.files,expected.files.length);assert.equal(result.uncertain,expected.uncertain_seed_entries.length);assert.equal(result.broken,0);assert.equal(result.overflow,false);checks.push(result);
 const priorities=await evaluate(`[...document.querySelectorAll('.priority > tbody > tr')].map(r=>[r.cells[0].innerText,Number(r.cells[2].textContent.replaceAll(',',''))])`);
 assert.deepEqual(priorities,expected.priority_top20.map(p=>[p.id,p.count]));
 for(const f of expected.files){
   const counts=await evaluate(`[...document.querySelectorAll('#${f.id} .groups > tbody > tr')].map(r=>Number(r.cells[2].textContent.replaceAll(',','')))`);
   assert.equal(counts.reduce((s,v)=>s+v,0),f.count);assert.equal(counts.length,f.diagnostic_groups);
 }
 const text=await evaluate('document.documentElement.textContent');
 assert(Object.keys(expected.cases).every(id=>text.includes(id)));
 for(const id of ['main-top20','main-syntax','priorities','uncertain','stacks','audit']){await click('a[href="#'+id+'"]');await screenshot(id);}
 const sample=expected.files[0];
 if(sample){
 await click('a[href="#'+sample.id+'"]');assert(await evaluate('document.getElementById('+JSON.stringify(sample.id)+').open'));await screenshot('expanded-file');
 await evaluate(`document.querySelector('.search').value=${JSON.stringify(sample.path)};filterFiles(document.querySelector('.search'))`);
 assert.equal(await evaluate(`document.querySelectorAll('details.file-bucket:not([hidden])').length`),1);
 await evaluate(`document.querySelector('.search').value='';filterFiles(document.querySelector('.search'))`);
 }
 const main=await evaluate(`[...document.querySelectorAll('.main-ranking > tbody > tr')].map(r=>[r.cells[0].innerText,Number(r.cells[2].textContent.replaceAll(',',''))])`);
 assert.deepEqual(main,expected.seed_top20.map(p=>[p.id,p.count]));
 assert(await evaluate(`!!(document.getElementById('main-top20').compareDocumentPosition(document.getElementById('consolidation')) & Node.DOCUMENT_POSITION_FOLLOWING)`));
 if(await evaluate('!!document.getElementById("patch-submissions-data")')){
   const draft=JSON.parse(await readFile(path.join(bundle,'patch-submissions.template.json'),'utf8'));
   const embedded=await evaluate('JSON.parse(document.getElementById("patch-submissions-data").textContent)');
   assert.deepEqual(embedded,draft);
   await click('a[href="#patch-submissions"]');await screenshot('patch-submissions');
   const downloadDir=path.join(output,'downloads');await mkdir(downloadDir,{recursive:true});
   await command('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloadDir},null);
   await evaluate('downloadPatchSubmissions()');
   let downloaded;
   for(let attempt=0;attempt<50;attempt++){
     try{downloaded=JSON.parse(await readFile(path.join(downloadDir,'patch-submissions.json'),'utf8'));break;}
     catch{await delay(100);}
   }
   assert.deepEqual(downloaded,draft);
   checks.push({embedded_patch_template_matches_companion:true,patch_template_download_verified:true,draft_submissions:draft.submissions.length});
 }
 await command('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});await evaluate('scrollTo(0,0)');
 assert.equal(await evaluate('document.documentElement.scrollWidth>innerWidth'),false);await screenshot('mobile');
 outcome={status:'passed',browser:version.product,checks,screenshots,priority_counts_verified:true,every_file_diagnostic_sum_verified:true,all_case_ids_present:true,file_filter_verified:true};
} catch (error) {
  outcome = {status: 'failed', checks, error: String(error.stack || error)};
  process.exitCode = 1;
} finally {
  await writeFile(path.join(output, 'browser-verification.json'), JSON.stringify(outcome, null, 2));
  await writeFile(path.join(output, 'browser.stderr.txt'), stderr);
  const exited = new Promise(resolve => child.once('exit', resolve));
  await command('Browser.close', {}, null).catch(() => {});
  await Promise.race([exited, delay(2000)]);
  if (child.exitCode === null && child.signalCode === null) child.kill();
  await Promise.race([exited, delay(2000)]);
  // Only this tool's spawned browser and pipes are owned here. A Windows Chrome
  // shutdown can acknowledge Browser.close while leaving its child pipe open.
  for (const stream of child.stdio) stream?.destroy();
  child.unref();
  console.log(JSON.stringify(outcome, null, 2));
}




