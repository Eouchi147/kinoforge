// node render.mjs <timeline.json> <out dir> <shard> <of> | ... at 1.5,8,20 | node render.mjs thumb <out dir> <film> [art folder]
import {createRequire} from 'module'; const {chromium}=createRequire(import.meta.url)('playwright'); import fs from 'fs'; import http from 'http'; import path from 'path'; import {spawn} from 'child_process'
let [tl,out,a,b]=process.argv.slice(2), th=tl=='thumb', F=th?{size:a=='cave'?[1920,1080]:[1080,1920]}:JSON.parse(fs.readFileSync(tl)); fs.mkdirSync(out,{recursive:true})
const root=path.resolve(import.meta.dirname,'..'), ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.svg':'image/svg+xml','.webp':'image/webp','.woff2':'font/woff2'}
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(root)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':ty[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0)
const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}), pg=await br.newPage({viewport:{width:F.size[0],height:F.size[1]}})
pg.on('pageerror',e=>{console.error('page',e);process.exit(1)}); pg.on('console',m=>m.type()=='error'&&console.error(m.text()))
await pg.goto(`http://127.0.0.1:${srv.address().port}/noor-films/${F.page||'film.html'}`); if(!th){await pg.waitForFunction(()=>typeof init=='function');await pg.evaluate(f=>init(f),F)}
const shot=async(t,q=93)=>{await pg.evaluate(t=>frame(t),t);for(let k=0;;k++)try{return await pg.screenshot({type:'jpeg',quality:q,timeout:120000})}catch(e){if(k>2)throw e}}
if(th){await pg.evaluate(([k,r])=>thumb(k,r),[a,b]);fs.writeFileSync(`${out}/${a}-thumb.jpg`,await pg.screenshot({type:'jpeg',quality:92}))}
else if(a=='cues')fs.writeFileSync(`${out}/${path.basename(tl,'.json')}.cues.json`,JSON.stringify(await pg.evaluate(()=>window.CUES||[])))
else if(a=='at'){const C_=await pg.evaluate(()=>window.CUTS||[]);if(b.startsWith('auto')){const u=(b.split(':')[1]||'.7').split(';').map(Number);b=C_.flatMap((c,i)=>u.map(k=>(c+k*((C_[i+1]??F.dur)-c)).toFixed(2))).join(',')}for(const t of b.split(','))fs.writeFileSync(`${out}/${path.basename(tl,'.json')}-${t}.jpg`,await shot(+t,88))}
else{const N=Math.ceil(F.dur*F.fps),s=Math.floor(N*a/b),e=Math.floor(N*(+a+1)/b),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',F.fps,'-i','-','-c:v','libx264','-preset','medium','-crf',process.env.CRF||'17','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-color_range','tv',`${out}/${path.basename(tl,'.json')}-${String(a).padStart(2,'0')}.mp4`],{stdio:['pipe','inherit','inherit']})
 for(let i=s;i<e;i++)if(!ff.stdin.write(await shot(i/F.fps)))await new Promise(r=>ff.stdin.once('drain',r)); ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('frames',e-s)}
await br.close();srv.close()
