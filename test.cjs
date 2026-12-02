const fs=require("fs")
const {sample,score}=Function(fs.readFileSync('weights.js','utf8')+'\n'+fs.readFileSync('score.js','utf8')+'\nreturn {sample,score}')()
const checks=require("./checks.json")
let j=0
for(const l of "LT")for(let i=0;i<25;i++){
 const x=sample(l); x[i]=1-x[i]
 require("assert")(Math.abs(score(x)-checks[j++])<1e-10)
}
console.log(j+" passed")