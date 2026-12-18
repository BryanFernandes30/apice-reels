import {createRequire} from 'node:module'; const {chromium}=createRequire('/opt/npm-tools/index.js')('playwright');
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const [,, specPath, outDir, prefix] = process.argv; const spec=JSON.parse(readFileSync(specPath,'utf8'));
const html=readFileSync(new URL('./template.html', import.meta.url),'utf8').replace('__SPEC__',JSON.stringify(spec))
 .replace('</style>','html,body{height:1350px!important}.layer{top:250px!important;bottom:190px!important}.brand{top:96px!important}#bar,#glow{display:none}#bg{height:1350px}</style>');
mkdirSync(outDir,{recursive:true}); const f=`/tmp/_static_${process.pid}.html`; writeFileSync(f,html);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1}); await pg.goto('file://'+f); await pg.waitForTimeout(400);
let t0=0; const n=spec.scenes.length;
for(let i=0;i<n;i++){ const d=spec.scenes[i].dur; const t=t0+Math.min(d-0.6,1.6); await pg.evaluate(t=>window.render(t),t);
 await pg.screenshot({path:`${outDir}/${prefix}-${String(i+1).padStart(2,'0')}.jpg`,type:'jpeg',quality:92}); t0+=d; }
await b.close(); console.log('ok',n);
