const {chromium}=require('playwright'),assert=require('assert')
const url=file=>require('url').pathToFileURL(process.cwd()+'/'+file).href
;(async()=>{
const b=await chromium.launch({...(process.env.CHROME_PATH ? {executablePath:process.env.CHROME_PATH} : {channel:'chrome'}),args:['--disable-gpu']})
try{
const p=await b.newPage({viewport:{width:360,height:800}})
await p.goto(url('practice.html'))
const cases=[null,[8],[2],[2,7,10,11,12,13,14,17,22]]
cases.push(...[[0,5,1,2,3],[0,1,2,3,5,6,7,8,10,11,12,13],[0,1,2],[0,1,2],[1],[0,1,2,3,4]])
cases.push(...[[0,5,10,15,20,21,22,23,24,4],[0],[6],[5,10,15,20,21,22,23,24],[1,2,3]])
cases.push(...[[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4,5,6,7,8],[0,1,2,3,4,5,6,7,8,9],[0,1,2,3,4,5,6],[0,1,2]])
cases.push(...[[0,1],[0,1,2,3],[0,1],[0,1,2],[0,1],[0,1],[0,1,2]])
cases.push(...[[0,1,2,3],[0,1,2,3,4],[0,1,2,3],[0,1],[0,1],[0,1,2,3]])
cases[31]=[5,6]
cases.push(...[])
cases.push(...[[1,2,3,4,5,7,10,12,15,17,20,21,23,24],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],[0,1,2,3,4],[0,5,10,15,20],[0,1,2,3,4,5,6,7,8,9]])
cases.push(...[[0,1,2,3],[0,1,2],[0,1,2,3],[0,1,2],[0,1,2,3],[0,1,2,3,4,5,6,7],[0,1,2]])
cases.push(...[[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24],[0,1],[0],[0],[0,1,2,3,4,5,6],[0,1]])
cases.push(...[[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24],[0,1,2,3,4,5],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],[0,1,2,3],[0,1,2,3,4,5],[0,1,2,3,4,5,6,7],[0,1,2]])
cases.push(...[[0,1],[0,1,2,3,4,5,6,7],[0,1],[0,1,2,3],[0,1],[0,1,2]])
cases.push(...[[0,1,2,3,4,5,6,7,8,9,10,11],[0,1,2,3],[0,1,2,3,4],[0],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17],[0,1,2]])

assert.equal(await p.evaluate(cases=>{
 answer(true)
 for(let i=1;i<cases.length;i++){
 location.hash=i+1;show()
 for(const j of cases[i])grid.children[j].click()
 verify.click()
 if(document.body.scrollWidth>360)throw Error('overflow '+i)
 }
 return done.size
},cases),72)
await p.reload()
assert.equal(await p.evaluate(()=>done.size),72)
await p.locator('footer summary').click()
const downloading=p.waitForEvent('download')
await p.locator('#saveCopy').click()
const file=await downloading
await p.evaluate(()=>{done.clear();updateProgress()})
await p.locator('#restore').setInputFiles(await file.path())
await p.waitForFunction(()=>done.size===72,null,{timeout:3000})
await p.locator('#menu').selectOption("54")
await p.waitForFunction(()=>page===54)
await p.locator('#lesson summary').last().press('Enter')
await p.locator('#lesson input').press('Home')
assert.equal(await p.locator('meter').evaluate(m=>m.value),0.5)
await p.goto(url('app.html'))
await p.locator('#demo').press('Enter')
await p.locator('#predict').click()
assert((await p.locator('#result').innerText()).startsWith('A'))
await p.locator('#loader').setInputFiles('model.json')
await p.waitForFunction(()=>sourceLine.textContent.includes('model.json'),null,{timeout:2000})
await p.locator('summary').click()
await p.locator('#add').click()
assert.equal(await p.evaluate(()=>records.length),1)
await p.locator('#undo').click()
assert.equal(await p.evaluate(()=>records.length),0)
await p.locator('#loader').setInputFiles({name:'bad.json',mimeType:'application/json',buffer:Buffer.from('{}')})
await p.waitForFunction(()=>result.textContent.includes('মেলেনি'))
const fixtures=require('./parity.json')
for(const [image,,expected] of fixtures){
 assert.deepStrictEqual(await p.evaluate(x=>center(x),image),expected)
}
const err=await p.evaluate(rows=>Math.max(...rows.flatMap(([x,z])=>logits(x,params).map((s,i)=>Math.abs(s-z[i])))),fixtures)
assert(err<1e-8)
console.log('72 lessons, reload, keyboard, model import, max score error',err)
}finally{await b.close()}
})()