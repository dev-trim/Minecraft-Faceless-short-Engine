import path from 'node:path'; import fs from 'node:fs';
const TMP=process.env.REMOTION_TMP; if(TMP){fs.mkdirSync(TMP,{recursive:true}); process.env.TEMP=process.env.TMP=process.env.TMPDIR=TMP;}
const {bundle}=await import('./scripts/lib/bundle.mjs'); const {renderFrames,selectComposition}=await import('@remotion/renderer');
const root=process.cwd(),slug='minecraft-secrets',base='short'; const binariesDirectory=path.join(root,'remotion-binaries'); const cfg=JSON.parse(fs.readFileSync(path.join(root,'projects',slug,'anim/project.json'),'utf8')); const inputProps={base:`${cfg.stage.replace(/^public\//,'')}/${base}`};
const chrome=process.env.REMOTION_CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe', chromiumOptions={gl:'angle'};
const serveUrl=await bundle({entryPoint:path.join(root,'src/index.ts'),publicDir:path.join(root,'public')}); const composition=await selectComposition({serveUrl,id:cfg.comp60,inputProps,browserExecutable:chrome,chromiumOptions,binariesDirectory});
const out=path.join(root,'out/minecraft-secrets/final/frames'); fs.mkdirSync(out,{recursive:true});
await renderFrames({composition,serveUrl,inputProps,outputDir:out,imageFormat:'jpeg',jpegQuality:94,scale:1,frameRange:[0,3241],concurrency:1,muted:true,browserExecutable:chrome,chromiumOptions,timeoutInMilliseconds:180000,binariesDirectory,onFrameUpdate:(done,frame,ms)=>{if(done%60===0)console.log(`frames ${done}/3242 last=${frame} ${ms}ms`);},onBrowserLog:l=>l.type==='error'&&console.error(l.text)});
console.log('Rendered complete image sequence to',out);

