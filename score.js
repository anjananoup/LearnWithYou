function sample(l){return Array.from({length:25},(_,i)=>Number(l==='L'?i%5===0||i>=20:l==='T'&&(i<5||i%5===2)))}
function score(x){return x.reduce((a,v,i)=>a+v*weights[i],0)}