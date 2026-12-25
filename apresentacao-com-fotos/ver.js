const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const d=JSON.parse(fs.readFileSync('project/deck.json')),css=fs.readFileSync('project/deck.css','utf8');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});fs.mkdirSync('shots',{recursive:true});
const only=process.argv.slice(2);let i=0;
for(const id of d.order){i++;if(only.length&&!only.includes(id))continue;
let s=fs.readFileSync(`project/slides/${id}.html`,'utf8').replace(/<aside>[\s\S]*<\/aside>/,'').replace(/src="[^"]*"/g,m=>{const k=(m.match(/fotos\/(\w+)\.jpg/)||[])[1]||id;return `src="file://${process.cwd()}/fotos/${k}.jpg"`});
const h=`<html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400..800&family=Nunito+Sans:wght@400..800&display=swap"><style>*{margin:0}section{position:absolute;width:1920px;height:1080px;overflow:hidden;left:0;top:0}${css}</style></head><body style="margin:0">${s}</body></html>`;
fs.writeFileSync('v.html',h);await p.goto('file://'+process.cwd()+'/v.html',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:`shots/${String(i).padStart(2,'0')}-${id}.jpg`,type:'jpeg',quality:70});}
await b.close()})()
