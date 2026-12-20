// Portable review file generated from the actual static HTML. The website itself stays multi-page.
import fs from "node:fs/promises";
import path from "node:path";
const dist=path.resolve("dist"), dest=path.resolve(process.argv[2]||"review.html");
const mime={".woff":"font/woff",".svg":"image/svg+xml",".png":"image/png",".jpg":"image/jpeg",".jpeg":"image/jpeg",".webp":"image/webp",".pdf":"application/pdf"};
async function data(uri,folder){
  const target=path.resolve(folder,decodeURIComponent(uri));
  if(!target.startsWith(dist+path.sep))throw Error("Invalid local asset: "+uri);
  const type=mime[path.extname(target).toLowerCase()];
  if(!type)throw Error("Unsupported file: "+target);
  return "data:"+type+";base64,"+(await fs.readFile(target)).toString("base64");
}
async function replaceAsync(s,re,fn){
  const matches=[...s.matchAll(re)], replacements=await Promise.all(matches.map(x=>fn(...x)));
  let out="",last=0;
  for(let i=0;i<matches.length;i++){const m=matches[i];out+=s.slice(last,m.index)+replacements[i];last=m.index+m[0].length}
  return out+s.slice(last);
}
async function inlineMain(file){
  const s=await fs.readFile(file,"utf8");
  let main=s.match(/<main>([\s\S]*?)<\/main>/)?.[1];
  if(!main)throw Error("Missing main: "+file);
  main=await replaceAsync(main,/src="([^"]+)"/g,async(full,uri)=>/^https?:|^data:/.test(uri)?full:'src="'+await data(uri,path.dirname(file))+'"');
  main=await replaceAsync(main,/href="([^"]+\.(?:pdf|png))"/g,async(full,uri)=>/^https?:/.test(uri)?full:'href="'+await data(uri,path.dirname(file))+'"');
  main=main.replace(/<a class="preview-full-size"[^>]*>View full size<\/a>/g,"");
  main=main.replace(/href="tools\/([a-z0-9-]+)\/index.html"/g,'href="#tool-$1"').replace(/href="\.\.\/([a-z0-9-]+)\/index\.html"/g,'href="#tool-$1"').replace(/href="\.\.\/\.\.\/index.html#tools"/g,'href="#tools"');
  return main;
}
let css=await fs.readFile(path.join(dist,"style.css"),"utf8");
css=await replaceAsync(css,/url\("(\.\/fonts\/[^"]+)"\)/g,async(full,uri)=>'url("'+await data(uri,dist)+'")');
const names=(await fs.readdir(path.join(dist,"tools"),{withFileTypes:true})).filter(d=>d.isDirectory()&&!["10-line-use-case","glossary-on-steroids"].includes(d.name)).map(d=>d.name).sort();
const pages=await Promise.all(names.map(async slug=>'<main id="tool-'+slug+'" class="review-page" hidden>'+await inlineMain(path.join(dist,"tools",slug,"index.html"))+'</main>'));
const home=await inlineMain(path.join(dist,"index.html"));
const header='<header class="topbar"><a class="brand" href="#top"><span class="brandmark" aria-hidden="true"><i></i><i></i><i></i><i></i></span>Proof Sprint</a><nav aria-label="Main navigation"><a href="#tools">Tools</a><a href="#about">About</a></nav></header>';
const routing=`<script>(function(){
 const home=document.getElementById("home"),pages=[...document.querySelectorAll(".review-page")];
 function route(){
  const h=location.hash.slice(1),page=pages.find(p=>p.id===h);
  home.hidden=!!page;pages.forEach(p=>p.hidden=p!==page);
  if(page){document.title=page.querySelector("h1").textContent+" | Proof Sprint";window.scrollTo(0,0);const heading=page.querySelector("h1");heading.setAttribute("tabindex","-1");heading.focus({preventScroll:true});}
  else{document.title="Proof Sprint | Tools for Thinking";if(h==="tools"||h==="about"){document.getElementById(h).scrollIntoView({block:"start"})}else window.scrollTo(0,0)}
 }
 addEventListener("hashchange",route);route();
})()</script>`;
await fs.writeFile(dest,'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Proof Sprint | Tools for Thinking</title><style>'+css+'</style></head><body><div class="wrap">'+header+'<main id="home">'+home+'</main>'+pages.join("")+'<footer class="footer"><a href="#top">Proof Sprint</a><span>Created by Pragati Sinha</span></footer></div>'+routing+'</body></html>');
console.log("Portable review: "+dest);
