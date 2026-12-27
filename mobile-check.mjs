import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {spawn} from 'node:child_process';
const server=spawn('python3',['-m','http.server','4173','--bind','127.0.0.1','--directory','dist'],{stdio:'ignore'});
const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const base='http://127.0.0.1:4173';
const slugs=(await fs.readdir('dist/tools')).sort();
let count=0;
try {
 for(const width of [320,375,390,430,768]){
  const ctx=await browser.newContext({viewport:{width,height:844},isMobile:width<768,hasTouch:width<768,deviceScaleFactor:1,acceptDownloads:true,permissions:['clipboard-read','clipboard-write']});
  const page=await ctx.newPage();
  page.on('pageerror',e=>console.error('Uncaught page error:',e.message));
  const open=async p=>{const r=await page.goto(base+p,{waitUntil:'domcontentloaded'});assert.equal(r.status(),200,p);await page.evaluate(()=>document.fonts.ready)};
  const noOverflow=async label=>{const m=await page.evaluate(()=>({width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}));assert.ok(m.scroll<=m.width+1,label+' overflow '+JSON.stringify(m));count++};
  await open('/');await noOverflow('home '+width);
  for(const cat of ['Understand','Plan','Evaluate','Improve','All']){
   await page.getByRole('button',{name:cat,exact:true}).click();
   const cards=await page.locator('.tile:visible').evaluateAll(nodes=>nodes.map(n=>({title:n.querySelector('.name').innerText,goals:n.dataset.goals.split('|')})));
   assert.ok(cards.length>0);
   if(cat!=='All')assert.ok(cards.every(c=>c.goals.includes(cat)));
   assert.deepEqual(cards.map(c=>c.title),cards.map(c=>c.title).sort((a,b)=>a.localeCompare(b,'en')));
   if(cat==='All')assert.equal(cards.length,26);
   if(cat==='Plan')assert.ok(cards.some(c=>c.title==='AI Pilot'));
   if(cat==='Evaluate')assert.ok(cards.some(c=>c.title==='Recovery Check'));
   if(cat==='Improve')assert.ok(cards.some(c=>c.title==='Adoption Funnel'));
  }
  for(const slug of slugs){
   await open('/tools/'+slug+'/index.html');
   await noOverflow(slug+' '+width);
   const buttons=await page.locator('.download-row a').evaluateAll(es=>es.map(e=>e.getBoundingClientRect().height));
   if(width<=430)assert.ok(buttons.every(h=>h>=44),slug+' small target');
   assert.equal(await page.locator('h1').count(),1);
   assert.equal(await page.getByRole('link',{name:'Download full PDF'}).count(),1);
   assert.equal(await page.locator('.pack-preview details[open]').count(),0);
   if(width===390){
    for(const detail of await page.locator('.pack-preview details').all()){
     await detail.locator('summary').click();
     assert.equal(await detail.getAttribute('open'),'');
     assert.ok(await detail.locator('img').isVisible());
     await noOverflow(slug+' expanded');
     await detail.locator('summary').click();
    }
   }
  }
  if(width===390){
   for(const [slug,button,file] of [['ai-feedback','Copy report template','report-template.txt'],['context-glossary','Copy glossary headers','glossary-template.tsv']]){
    await open('/tools/'+slug+'/index.html');
    await page.locator('.copyable summary').click();await noOverflow(slug+' copy panel');
    await page.getByRole('button',{name:button,exact:true}).click();
    await page.getByText('Copied to clipboard.',{exact:true}).waitFor();
    const actual=await page.evaluate(()=>navigator.clipboard.readText());
    assert.equal(actual,(await fs.readFile(path.join('dist/tools',slug,file),'utf8')).trimEnd());
    const d=page.waitForEvent('download');
    await page.getByRole('link',{name:slug==='ai-feedback'?'Download text file':'Download TSV'}).click();
    assert.ok(await (await d).path());
   }
   await open('/');await page.getByRole('button',{name:'Evaluate',exact:true}).click();
   await page.getByRole('link',{name:/^Proof Bar /}).click();await page.waitForURL(/proof-bar/);
   await page.getByText('Worked example',{exact:true}).click();
   assert.ok(await page.locator('.pack-preview details[open] img').isVisible());
   for(const [selector,ext] of [['.download-row a:first-child','.pdf'],['.download-row a:nth-child(2)','.png'],['.pack-preview details[open] a[download$=".pdf"]','.pdf']]){
    const event=page.waitForEvent('download');await page.locator(selector).click();const dl=await event;assert.ok(dl.suggestedFilename().endsWith(ext));assert.ok((await fs.stat(await dl.path())).size>0);
   }
   await page.getByRole('link',{name:'← All tools'}).click();await page.waitForURL(/index.html#tools/);assert.equal(await page.locator('.tile:visible').count(),26);
  }
  console.log('Passed',width+'px:',slugs.length+' tool pages, five gallery filters, all primary downloads accessible',width===390?'expanded boards, clipboard, and downloads tested':'');
  await ctx.close()
 }
 console.log('PASS',count,'viewport/expanded-layout checks');
} finally{await browser.close();server.kill()}
