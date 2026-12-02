const fs=require('fs'),assert=require('assert')
const {lessons,sample}=Function('const bn=String;'+['score.js','lessons.js'].map(k=>fs.readFileSync(k,'utf8')).join('\n')+';return {lessons,sample}')()
const solutions=[null,[8],[2],[2,7,10,11,12,13,14,17,22]]
solutions.push(...[[0,5,1,2,3],[0,1,2,3,5,6,7,8,10,11,12,13],[0,1,2],[0,1,2],[1],[0,1,2,3,4]])
solutions.push(...[[0,5,10,15,20,21,22,23,24,4],[0],[6],[5,10,15,20,21,22,23,24],[1,2,3]])
solutions.push(...[[0,1,2,3,4],[0,1,2,3,4],[0,1,2,3,4,5,6,7,8],[0,1,2,3,4,5,6,7,8,9],[0,1,2,3,4,5,6],[0,1,2]])
solutions.push(...[[0,1],[0,1,2,3],[0,1],[0,1,2],[0,1],[0,1],[0,1,2]])
solutions.push(...[[0,1,2,3],[0,1,2,3,4],[0,1,2,3],[0,1],[0,1],[0,1,2,3]])
solutions[31]=[5,6]
solutions.push(...[])
solutions.push(...[[1,2,3,4,5,7,10,12,15,17,20,21,23,24],[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],[0,1,2,3,4],[0,5,10,15,20],[0,1,2,3,4,5,6,7,8,9]])
solutions.push(...[[0,1,2,3],[0,1,2],[0,1,2,3],[0,1,2],[0,1,2,3],[0,1,2,3,4,5,6,7],[0,1,2]])
solutions.slice(1).forEach((flips,i)=>{
 const [, ,start,read,check]=lessons[i+1],a=sample(start)
 assert(!check(a));read(a)
 flips.forEach(j=>a[j]^=1)
 assert(check(a),String(i+2));read(a)
})
console.log(solutions.length-1+' challenges passed')