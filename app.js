const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ',records=[]
let params=demoModel.params, ink=Array(25).fill(0)
function center(a){
 const rows=[],cols=[]
 a.forEach((v,i)=>{if(v){rows.push(Math.floor(i/5));cols.push(i%5)}})
 const offset=b=>Math.floor((4-Math.max(...b)-Math.min(...b))/2)
 const out=Array(25).fill(0)
 rows.forEach((r,i)=>out[5*(r+offset(rows))+cols[i]+offset(cols)]=1)
 return out
}
function logits(a,[W,b,V,c]){
 const layer=(x,m,bias)=>bias.map((v,j)=>x.reduce((s,n,i)=>s+n*m[i][j],v))
 return layer(layer(center(a),W,b).map(v=>Math.max(0,v)),V,c)
}
function draw(){
 ink.forEach((v,i)=>grid.children[i].setAttribute('aria-pressed',Boolean(v)))
 result.textContent=''
}
ink.forEach((_,i)=>{
 const b=document.createElement('button')
 b.setAttribute('aria-label','সারি '+(1+Math.floor(i/5))+' কলাম '+(1+i%5))
 b.onclick=()=>{ink[i]^=1;draw()}
 grid.append(b)
})
draw()
clearPad.onclick=()=>{ink.fill(0);draw()}
demo.onclick=()=>{ink=Array.from('0111010001111111000110001',Number);draw()}
predict.onclick=()=>{
 if(!ink.includes(1)){result.textContent='আগে আঁকো।';return}
 const z=logits(ink,params),best=Math.max(...z)
 result.textContent=alphabet[z.indexOf(best)]+' · স্কোর '+best.toFixed(4)
}
loader.onchange=async()=>{
 try{
  const f=loader.files[0];if(!f)return
  if(f.size>200000)throw Error()
  const m=JSON.parse(await f.text())
  function fits(a,[n,...rest]){
   return n?Array.isArray(a)&&a.length===n&&a.every(v=>fits(v,rest)):Number.isFinite(a)&&Math.abs(a)<1e6
  }
  if(m.letters!==alphabet||!Array.isArray(m.params)||m.params.length!==4||![[25,32],[32],[32,26],[26]].every((s,i)=>fits(m.params[i],s)))throw Error()
  params=m.params;sourceLine.textContent='চলছে '+f.name;draw()
 }catch{result.textContent='ফাইল মেলেনি। আগের মডেল চলছে।'}
}
for(const l of alphabet)label.add(new Option(l,l))
function report(){saved.textContent=records.length+' ছবি · '+new Set(records.map(r=>r[0])).size+'/26 অক্ষর'}
add.onclick=()=>{
 if(!ink.includes(1)||records.some(r=>center(r[1]).join()===center(ink).join())){saved.textContent='খালি বা একই ছবি। আবার আঁকো।';return}
 records.push([label.value,ink.slice()]);report();clearPad.click()
}
undo.onclick=()=>{const r=records.pop();if(r){[label.value,ink]=r;draw();report()}}
download.onclick=()=>{
 if(!records.length)return
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(records)]))
 a.download='writer.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}