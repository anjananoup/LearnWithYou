const fs=require('fs'),assert=require('assert')
const {lessons,sample}=Function('const bn=String;'+['score.js','lessons.js'].map(k=>fs.readFileSync(k,'utf8')).join('\n')+';return {lessons,sample}')()
const solutions=[null,[8],[2],[2,7,10,11,12,13,14,17,22]]
solutions.slice(1).forEach((flips,i)=>{
 const [, ,start,read,check]=lessons[i+1],a=sample(start)
 assert(!check(a));read(a)
 flips.forEach(j=>a[j]^=1)
 assert(check(a),String(i+2));read(a)
})
console.log(solutions.length-1+' challenges passed')