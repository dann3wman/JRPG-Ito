const fs=require('fs'),vm=require('vm'),assert=require('assert');const html=fs.readFileSync(process.argv[2],'utf8');const els={};let callback;
for(const id of ['play','pause','prev','next','speed','bg','current','previous','seek','status'])els[id]={value:id==='speed'?'1':id==='bg'?'#3a4148':'0',getContext:()=>({fillRect(){},drawImage(){},imageSmoothingEnabled:true})};
const c=vm.createContext({document:{getElementById:id=>els[id]},Image:class{},performance:{now:()=>0},requestAnimationFrame:fn=>callback=fn});
vm.runInContext(html.match(/<script>([\s\S]*)<\/script>/)[1],c);
vm.runInContext('image.onload()',c);els.play.onclick();callback(550);assert.match(els.status.textContent,/GQ03/);els.pause.onclick();callback(800);assert.match(els.status.textContent,/550 \/ 3600/);
els.next.onclick();assert.match(els.status.textContent,/GQ04/);els.prev.onclick();assert.match(els.status.textContent,/GQ03/);
els.speed.value='0.5';els.play.onclick();callback(1100);assert.match(els.status.textContent,/550 \/ 3600/);
els.seek.value='3600';els.seek.oninput();assert.match(els.status.textContent,/GQ01/);assert.match(els.status.textContent,/exposure 9/);
console.log('PASS: startup, normal/half speed, pause, stepping, seek, terminal pose. Mocked canvas logic only; no browser playback inspection.');
