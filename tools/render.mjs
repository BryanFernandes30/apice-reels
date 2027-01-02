import {createRequire} from 'node:module'; const {chromium}=createRequire('/opt/npm-tools/index.js')('playwright'); import {readFileSync,writeFileSync} from 'node:fs'; import {spawn} from 'node:child_process';
const [,, specPath, out] = process.argv; const spec = JSON.parse(readFileSync(specPath,'utf8'));
const html = readFileSync(new URL('./'+(spec.template||'template.html'), import.meta.url),'utf8').replace('__SPEC__', JSON.stringify(spec));
writeFileSync(`/tmp/_reel_${process.pid}.html`, html);
const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--no-sandbox']});
const pg = await b.newPage({viewport:{width:1080,height:1920}, deviceScaleFactor:1});
await pg.goto(`file:///tmp/_reel_${process.pid}.html`); await pg.waitForTimeout(400);
const total = await pg.evaluate(()=>window.TOTAL); const FPS=30, N=Math.round(total*FPS);
const ff = spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
const stills = (spec.stills||[]);
for(let f=0; f<N; f++){ const t=f/FPS; await pg.evaluate(t=>window.render(t), t);
  const buf = await pg.screenshot({type:'jpeg', quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  if(stills.some(s=>Math.abs(s-t)<1/FPS/2)) writeFileSync(`/tmp/still_${t.toFixed(1)}.jpg`, buf); }
ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('ok', N, 'quadros');
