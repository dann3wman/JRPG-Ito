const assert=require('node:assert/strict');
const {loadBattle}=require(process.cwd()+'/tools/lib/load-game');
const results=[];
function scenario(label,setup,expected,extra=''){
 const b=loadBattle({seed:17});
 b.run(`cfg.enc='orlen';G={party:ORDER.map(makePC),active:['kiri','natsu','kugai','sayo'],enemies:[],log:[],fx:{},pending:[],hum:20,void:{ct:null},melody:false};const e=makeFoe('orlen');G.enemies.push(e);e.od=100;byId('kiri').stress=95;byId('natsu').stress=150;byId('kugai').stress=99;byId('kugai').provoke=2;byId('sayo').stress=199;${setup};e.plan=planNext(e);`);
 const preview=b.run('planText(e)'),target=b.run('e.plan.target && e.plan.target.id');
 assert.equal(target,expected);
 b.run('execScripted(e)');
 if(extra)assert.equal(b.run(extra),true,label);
 results.push({label,preview,target,action:b.run('e.last'),stress:JSON.parse(b.run("JSON.stringify(G.party.filter(x=>G.active.includes(x.id)).map(x=>({id:x.id,stress:x.stress})))"))});
}
scenario('Lower absolute Stress but closer to check','','kiri',"e.last==='lament' && byId('kiri').stress===130 && byId('natsu').stress===150 && byId('kugai').provoke===2 && G.pending.some(x=>x.id==='kiri'&&x.type==='check')");
scenario('Flee threshold closer',"byId('natsu').stress=198",'natsu',"e.last==='lament' && byId('natsu').stress===200 && G.pending.some(x=>x.id==='natsu'&&x.type==='flee')");
scenario('Equal threshold distance favors higher Stress',"byId('natsu').stress=195",'natsu',"e.last==='lament'");
scenario('Earplugs retain target and halve rounded-up Stress',"byId('kiri').earplugs=3",'kiri',"byId('kiri').stress===113");
scenario('All active allies immune',"G.active=['sayo','kugai']",null,"byId('sayo').stress===199 && byId('kugai').stress===99 && G.log.some(x=>JSON.stringify(x).includes('Lament has no target'))");
const b=loadBattle({seed:17});b.run("cfg.enc='orlen';newGame();G.enemies=G.enemies.filter(x=>x.key==='orlen');const e=G.enemies[0];e.od=100;e.plan=planNext(e);G.melody=true;execScripted(e)");assert.equal(b.run('e.last'),'crozier');results.push({label:'Counter-Melody replaces Lament',action:b.run('e.last')});
console.log(JSON.stringify(results,null,2));
