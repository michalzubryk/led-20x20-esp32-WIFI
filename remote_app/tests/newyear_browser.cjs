// Run against a disposable localhost studio seeded with the holiday packs.
const {chromium}=require('playwright');
(async()=>{
const url=process.env.LED_TEST_URL;if(!url||!['localhost','127.0.0.1'].includes(new URL(url).hostname))throw Error('Local demo required');
const b=await chromium.launch({headless:true,args:['--no-sandbox'],...(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{})});
try{
 const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,httpCredentials:{username:process.env.BASIC_USER,password:process.env.BASIC_PASSWORD}});
 const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto(url);await p.waitForFunction(()=>document.querySelectorAll('#shapes .shape').length>=28);
 await p.locator('[data-tab="library"]').tap();await p.locator('#newyearShapes').tap();await p.waitForFunction(()=>document.querySelectorAll('#shapes .shape').length===4);
 const name='Nowy Rok · 10 → 0 · 2027 · fajerwerki';
 await p.getByRole('button',{name:'Wyświetl '+name,exact:true}).tap();
 const state=()=>p.evaluate(()=>fetch('/api/state').then(r=>r.json()));
 const pixels=()=>p.evaluate(()=>fetch('/api/preview').then(r=>r.arrayBuffer()).then(b=>JSON.stringify(Array.from(new Uint8Array(b)))));
 const sid=(await state()).scene.shapeId;await p.waitForTimeout(100);const first=await pixels();await p.waitForTimeout(1100);
 if(await pixels()===first)throw Error('Countdown did not advance');
 await p.locator('[data-tab="library"]').tap();await p.getByRole('button',{name:'Edytuj '+name,exact:true}).tap();
 if(await p.locator('#durationMs').inputValue()!=='1000')throw Error('Countdown time lost');
 for(let i=0;i<11;i++)await p.locator('#nextFrame').tap();
 if(await p.locator('#durationMs').inputValue()!=='2000')throw Error('Year hold lost');
 await p.locator('#nextFrame').tap();if(await p.locator('#durationMs').inputValue()!=='200')throw Error('Fireworks time lost');
 await p.locator('#removeFrame').tap();await p.locator('#undo').tap();
 if(!(await p.locator('#frameLabel').textContent()).includes('/ 32'))throw Error('Undo frame count');
 await p.locator('#saveShape').tap();await p.waitForFunction(()=>document.querySelector('#toast').textContent==='Zapisano kształt');
 const saved=await p.evaluate(id=>fetch('/api/shapes/'+id).then(r=>r.json()),sid);
 if(JSON.stringify(saved.durationsMs)!==JSON.stringify([...Array(11).fill(1000),2000,...Array(20).fill(200)]))throw Error('Edit/save corrupted timeline');
 if(process.env.SCREENSHOT_PATH){await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:process.env.SCREENSHOT_PATH,fullPage:true})}
 await p.getByRole('button',{name:'Wyświetl '+name,exact:true}).tap();await p.locator('#animate').uncheck();await p.locator('#apply').tap();await p.waitForTimeout(200);
 const frozen=await pixels();await p.waitForTimeout(1100);if(await pixels()!==frozen)throw Error('Freeze failed');
 if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))throw Error('Mobile overflow');
 if(errors.length)throw Error(errors.join('\n'));
 console.log('New Year mobile filter, countdown, per-frame editing, undo, save, freeze: PASS');
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exit(1)});
