import fs from 'node:fs/promises';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {marked} from "./vendor/marked.mjs";

const root=process.cwd(), out=path.join(root,"dist");
await fs.rm(out,{recursive:true,force:true});
await fs.mkdir(out,{recursive:true});
const stylesheet=await fs.readFile(path.join(root,"style.css"));
const styleVersion=createHash("sha256").update(stylesheet).digest("hex").slice(0,12);
await fs.writeFile(path.join(out,"style.css"),stylesheet);
await fs.cp(path.join(root,"fonts"),path.join(out,"fonts"),{recursive:true});
await fs.cp(path.join(root,"assets"),path.join(out,"assets"),{recursive:true});
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const categoryOrder=["Understand","Plan","Evaluate","Improve"];
const linkedin="https://www.linkedin.com/in/pragatisinha";
const titleLine="Free, downloadable canvases and guides for deciding what to build, change, or improve at work.";
// The default is for thinking surfaces. A reporting card and a living glossary
// have different jobs, so their guidance describes the actual way to use them.
const defaultUseNote="Use it as a thinking surface, not a checklist.";
// Editable formats are provided only where the work is naturally text or a table.
const copyables={
  "ai-feedback":{file:"report-template.txt",heading:"Copyable report template",note:"Copy the prompts into an email or support ticket, or download the text file.",button:"Copy report template",download:"Download text file",downloadName:"AI Feedback.txt"},
  "context-glossary":{file:"glossary-template.tsv",heading:"Copyable glossary headers",note:"Copy the seven column headers and paste into the first cell of a spreadsheet. Add one row per term.",button:"Copy glossary headers",download:"Download TSV",downloadName:"Context Glossary.tsv"}
};
const useNotes={
  "ai-feedback":"Share what you know and flag what you don’t.",
  "context-glossary":"Adapt the table to your business."
};
const entries=(await fs.readdir(path.join(root,"tools"),{withFileTypes:true})).filter(e=>e.isDirectory()).sort((a,b)=>a.name.localeCompare(b.name));
// Source folders keep their original names. This maps each one to its public address.
const neighbors=JSON.parse(await fs.readFile('neighbors.json','utf8'));
const items=[];
for(const e of entries){
  if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(e.name))throw Error("Invalid folder name: "+e.name);
  const slug=e.name;
  const folder=path.join(root,"tools",e.name), dest=path.join(out,"tools",slug);
  const source=(await fs.readFile(path.join(folder,"README.md"),"utf8")).replace(/\r\n/g,"\n");
  const first=source.match(/^# ([^\n]+)\n+\*([^\n]+)\*\s*\n/);
  if(!first)throw Error("Missing title or subtitle in "+e.name);
  const [,title,subtitle]=first;
  if(!subtitle.trim().endsWith("?"))throw Error("Use the reader’s question as the card subtitle in "+e.name);
  let body=source.slice(first[0].length).trim();
  const meta=body.match(/^Categor(?:y|ies): ([^\n]+)\n(?:Context: ([^\n]+)\n)?(?:Detailed prompts: (\d+)\n)?(?:Lean caption: ([^\n]+)\n)?/);
  if(!meta)throw Error("Missing Categories in "+e.name);
  const goals=[...new Set(meta[1].split("|").map(v=>v.trim()).filter(Boolean))];
  if(!goals.length||goals.some(g=>!categoryOrder.includes(g)))throw Error("Invalid category in "+e.name);
  const context=meta[2]?.trim()||"";
  const promptCount=meta[3]?Number(meta[3]):null;
  const leanCaption=meta[4]?.trim()||"Space to think and work through the tool.";
  body=body.slice(meta[0].length).trim();
  const files=await fs.readdir(folder);
  if(!files.includes("canvas.png")||!files.includes("canvas.pdf"))throw Error("Incomplete canvas in "+e.name);
  await fs.mkdir(dest,{recursive:true});
  const icon=files.includes("icon.svg")?"icon.svg":"canvas.png";
  const alt=(f,fallback)=>body.match(new RegExp("!\\[([^\\]]+)\\]\\("+f.replace(".","\\.")+"\\)"))?.[1].trim()||fallback;
  const coverAlt=alt("canvas.png",title+" tool");
  const png=await fs.readFile(path.join(folder,"canvas.png"));
  const canvasWidth=png.readUInt32BE(16), canvasHeight=png.readUInt32BE(20);

  const detailed=files.includes("detailed.png");
  const detailAlt=detailed?alt("detailed.png",title+" detailed canvas"):"";
  const extraCanvas=files.filter(f=>/^canvas-part-[0-9]+\.png$/.test(f)).sort((a,b)=>Number(a.match(/\d+/)[0])-Number(b.match(/\d+/)[0])).map(f=>({file:f,alt:alt(f,title+" continued")}));
  const reference=files.includes("reference.png");
  const referenceAlt=reference?alt("reference.png",title+" visual reference"):"";
  const examples=files.filter(f=>/^example(?:-[a-z0-9]+)*\.png$/.test(f)).sort().map(f=>({file:f,alt:alt(f,title+" worked example")}));
  // The asset section is converted to accessible, consistent previews rather than repeated inside the article.
  const toolStart=body.search(/^## The tool\s*$/m);
  if(toolStart!==-1)body=body.slice(0,toolStart).trim();
  const headings=[...body.matchAll(/^## (.+)$/gm)].map(m=>m[1].trim());
  if(headings[0]!=="What is it?"||headings[1]!=="How to use it")throw Error("Expected What is it? and How to use it in "+e.name);
  if(headings.filter(h=>h==="Worth remembering").length!==1)throw Error("Expected exactly one Worth remembering section in "+e.name);
  const takeaway=body.match(/^## Worth remembering\s*\n([\s\S]*?)(?=^## |(?![\s\S]))/m);
  if(!takeaway?.[1].trim())throw Error("Empty Worth remembering section in "+e.name);
  // Keep quotation marks and colons out of download filenames; preserve existing links.
  const downloadName=title.replace(/[“”:]/g,"")+" Guide and Tool.pdf";
  const refs=new Set(["canvas.png",icon,...(detailed?["detailed.png"]:[]),...(reference?["reference.png"]:[]),...extraCanvas.map(e=>e.file),...examples.map(e=>e.file)]);
  for(const match of body.matchAll(/\]\(([^)]+)\)/g)){
    const ref=match[1].trim();
    if(/^[a-zA-Z0-9_.-]+\.(?:png|jpg|jpeg|webp|svg|pdf)$/i.test(ref))refs.add(ref);
  }
  for(const f of refs){if(!files.includes(f))throw Error("Missing asset "+e.name+"/"+f);await fs.copyFile(path.join(folder,f),path.join(dest,f))}
  await fs.copyFile(path.join(folder,"canvas.pdf"),path.join(dest,downloadName));
  // Keep bookmarks to the former guide useful.
  await fs.copyFile(path.join(folder,"canvas.png"),path.join(dest,"guide.png"));
  for(const file of refs) if(file.endsWith(".png")&&files.includes(file.replace(".png","-sheet.pdf"))){
    const sheet=file.replace(".png","-sheet.pdf");
    await fs.copyFile(path.join(folder,sheet),path.join(dest,sheet));
  }
  const copyable=copyables[slug];
  if(copyable){
    if(!files.includes(copyable.file))throw Error("Missing copyable template in "+slug);
    const text=await fs.readFile(path.join(folder,copyable.file),"utf8");
    await fs.copyFile(path.join(folder,copyable.file),path.join(dest,copyable.file));
    copyable.text=text.trimEnd();
  }
  items.push({copyable,slug,title,subtitle,goals,context,icon,coverAlt,detailAlt,detailed,extraCanvas,examples,reference,referenceAlt,promptCount,leanCaption,downloadName,body,canvasWidth,canvasHeight});
}
function layout(title,desc,main,base){
  return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="'+esc(desc)+'"><title>'+esc(title)+'</title><link rel="stylesheet" href="'+base+'style.css?v='+styleVersion+'"></head><body><div class="wrap"><header class="topbar"><a class="brand" href="'+base+'index.html"><span class="brandmark" aria-hidden="true"><i></i><i></i><i></i><i></i></span>Proof Sprint</a><nav aria-label="Main navigation"><a href="'+base+'index.html#tools">Tools</a><a href="'+base+'index.html#about">About</a></nav></header><main>'+main+'</main><footer class="footer"><a href="'+base+'index.html">Proof Sprint</a>'+(base==='./'?'':'<span>Created by Pragati Sinha</span>')+'</footer></div></body></html>';
}
const categories=categoryOrder.filter(c=>items.some(t=>t.goals.includes(c)));
items.sort((a,b)=>a.title.localeCompare(b.title, 'en'));
const filters=["All",...categories].map((c,i)=>'<button type="button" class="filter" aria-pressed="'+(i===0)+'" data-category="'+esc(i===0?"__all":c)+'">'+esc(c)+'</button>').join("");
const gallery=items.map(t=>'<a class="tile" data-goals="'+esc(t.goals.join("|"))+'" href="tools/'+t.slug+'/index.html"><div class="tile-copy"><div class="name">'+esc(t.title)+'</div><p class="desc">'+esc(t.subtitle)+'</p>'+'</div><div class="symbol"><img src="tools/'+t.slug+'/'+t.icon+'" alt=""></div></a>').join("");
const filterScript='<script>(()=>{const controls=[...document.querySelectorAll(".filter")];const cards=[...document.querySelectorAll(".tile")];controls.forEach(b=>b.addEventListener("click",()=>{controls.forEach(c=>c.setAttribute("aria-pressed",String(c===b)));cards.forEach(card=>card.hidden=b.dataset.category!=="__all"&&!card.dataset.goals.split("|").includes(b.dataset.category))}))})();</script>';
const about='<section class="about" id="about"><img class="about-portrait" src="assets/pragati-sinha.webp" alt="Pragati Sinha" width="112" height="112" loading="lazy"><div class="about-copy"><h2>Hi, I’m Pragati.</h2><p>I like making complex things easier to think about.</p><p>I also have a slightly unfortunate tendency to turn everything into a framework.</p><p>I’ve spent over 15 years working across business and technology, helping teams figure out what to change, how technology can help, and when a simpler fix might do.</p><p>Along the way, I’ve found certain ways of thinking useful. Proof Sprint is where I share them as tools you can pick up, adapt, and make your own.</p><p><a href="'+linkedin+'">Connect with me on LinkedIn</a></p></div></section>';
const home='<section class="intro"><h1>Tools for Thinking</h1><p>'+esc(titleLine)+'</p><p class="byline">By <a href="'+linkedin+'">Pragati Sinha</a></p></section><section id="tools" aria-label="Browse tools"><div class="filters" role="group" aria-label="Choose what you want to do">'+filters+'</div><div class="gallery">'+gallery+'</div></section>'+about+filterScript;
await fs.writeFile(path.join(out,"index.html"),layout("Proof Sprint | Tools for Thinking",titleLine,home,"./"));
for(const t of items){
  const primary=t.detailed?"Lean canvas":t.extraCanvas.length?"Canvas, part 1":t.slug==="ai-feedback"?"Report card":"Blank canvas";
  const boards=[{file:"canvas.png",alt:t.coverAlt,label:primary},
    ...t.extraCanvas.map((e,i)=>({...e,label:"Canvas, part "+(i+2)})),
    ...(t.detailed?[{file:"detailed.png",alt:t.detailAlt,label:"Detailed canvas"+(t.promptCount?" ("+t.promptCount+" questions)":"")}]:[]),
    ...t.examples.map((e,i)=>({...e,label:"Worked example"+(t.examples.length===1?"":t.slug==="process-gate"?(i?", rethink":", map"):", part "+(i+1))})),
    ...(t.reference?[{file:"reference.png",alt:t.referenceAlt,label:"Visual reference"}]:[])];
  const count=boards.length;
  const pdfName=esc(t.title)+".pdf";
  const pngName=board=>esc(t.title+" - "+board.label+".png");
  const download='<div class="download-row"><a class="download" href="'+encodeURIComponent(t.downloadName)+'" download="'+pdfName+'">Download full PDF</a><a class="download png" href="canvas.png" download="'+pngName(boards[0])+'">Download PNG'+(t.extraCanvas.length?', part 1':'')+'</a>'+t.extraCanvas.map((e,i)=>'<a class="download png" href="'+esc(e.file)+'" download="'+pngName(boards[i+1])+'">Download PNG, part '+(i+2)+'</a>').join('')+'</div>'+
    '<p class="pack-note">PDF · '+count+(count===1?' page':' pages')+' · Non-fillable'+(t.slug==="process-audit"?' · Large format':'')+'<span>PNG · For online whiteboards</span></p>';
  const hasSymbol=t.icon==="icon.svg";
  const head='<header class="toolhead'+(hasSymbol?' has-symbol':'')+'"><a class="back" href="../../index.html#tools">← All tools</a><div class="tool-title-copy"><h1>'+esc(t.title)+'</h1><p>'+esc(t.subtitle)+'</p></div>'+(hasSymbol?'<div class="tool-symbol"><img src="'+t.icon+'" alt=""></div>':'')+'<div class="scope-meta">By Pragati Sinha</div><p class="make-own"><strong>Make it your own.</strong> '+esc(useNotes[t.slug]||defaultUseNote)+'</p></header>';
  const previews='<section class="pack-preview" aria-label="Canvas previews">'+boards.map((board,i)=>{
    const file=esc(board.file), label=esc(board.label), alt=esc(board.alt);
    const size=i?' loading="lazy"':' width="'+t.canvasWidth+'" height="'+t.canvasHeight+'"';
    const full='<a href="'+file+'" aria-label="View image: '+label+'">View image</a>';
    const png=i?'<a href="'+file+'" download="'+pngName(board)+'">Download PNG</a>':'';
    const pdf=count>1?'<a href="'+file.replace('.png','-sheet.pdf')+'" download="'+pngName(board).replace('.png','.pdf')+'" aria-label="Download this page (PDF): '+label+'">Download this page (PDF)</a>':'';
    const item='<img src="'+file+'" alt="'+alt+'"'+size+'><div class="board-links">'+full+pdf+png+'</div>';
    return i?'<details><summary>'+label+'</summary>'+item+'</details>':'<figure>'+item+'</figure>';
  }).join('')+'</section>';
  const picks=neighbors[t.slug]??[];
  const related=picks.map(slug=>items.find(x=>x.slug===slug));
  if(related.includes(t)||related.some(x=>!x)||new Set(picks).size!==picks.length||picks.length>3)throw Error("Bad related tool for "+t.slug);

  const more=related.length?'<section class="related" aria-labelledby="related-heading"><h2 id="related-heading">More to explore</h2><ul>'+related.map(x=>'<li><a href="../'+x.slug+'/index.html">'+esc(x.title)+'</a><p>'+esc(x.subtitle)+'</p></li>').join("")+'</ul></section>':"";
  const c=t.copyable;
  const copyPanel=c?'<details class="copyable"><summary>'+esc(c.heading)+'</summary><p>'+esc(c.note)+'</p><textarea class="template-text" readonly aria-label="'+esc(c.heading)+'" rows="'+(t.slug==="ai-feedback"?9:3)+'">'+esc(c.text)+'</textarea><div class="copy-actions"><button class="download png copy-button" type="button">'+esc(c.button)+'</button><a href="'+esc(c.file)+'" download="'+esc(c.downloadName)+'">'+esc(c.download)+'</a></div><p class="copy-status" role="status" aria-live="polite"></p></details><script>(()=>{const panel=document.querySelector(".copyable"),button=panel.querySelector(".copy-button"),field=panel.querySelector("textarea"),status=panel.querySelector(".copy-status");button.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(field.value);status.textContent="Copied to clipboard."}catch{field.focus();field.select();status.textContent="Template selected. Copy it using your device’s copy command."}})})();</script>':'';
  const body=head+download+copyPanel+previews+'<article>' +marked.parse(t.body)+more+'</article>';
  const publishedFolder=path.join(out,"tools",t.slug);
  await fs.writeFile(path.join(publishedFolder,"index.html"),layout(t.title+" | Proof Sprint",t.subtitle,body,"../../"));
}
console.log("Generated "+items.length+" tools. Active filters: "+categories.join(", "));
