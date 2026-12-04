const first=lesson.innerHTML,done=new Set()
let page=0
try{for(const i of JSON.parse(localStorage.getItem('learn-you')||'[]'))done.add(i)
if(localStorage.getItem('bujhinai-1'))done.add(0)}catch{}
function updateProgress(){
 menu.replaceChildren()
 let group
 const starts=[0,4,10,15,21,28,34,39,46,52,60,66]
 const names=['ছবি','পাটিগণিত','নিয়ম','Colab','Python','ম্যাট্রিক্স','ডেটা','ঢাল','L ও T','নেটওয়ার্ক','টিউনিং','অ্যাপ']
 lessons.forEach(([title],i)=>{
 const j=starts.indexOf(i)
 if(j>=0){group=document.createElement('optgroup');group.label=bn(j+1)+' · '+names[j];menu.append(group)}
 group.append(new Option((done.has(i)?'✓ ':'')+bn(i+1)+' · '+title,i))
 })
 menu.value=page
 statusLine.textContent=bn(done.size)+' / ৭২ উত্তর মিলেছে'
 try{localStorage.setItem('learn-you',JSON.stringify([...done]))}catch{msg.textContent='এই ব্রাউজারে রাখা যাচ্ছে না। কপি নামাও।'}
}
function mark(){done.add(page);updateProgress()}
function show(){
 page=Number(location.hash.slice(1))-1
 if(!Number.isInteger(page)||!lessons[page])page=0
 const [title,body,start,read,check,hint,why]=lessons[page]
 lesson.innerHTML=page?'<small>পাঠ '+bn(page+1)+'</small><h1>'+title+'</h1>'+body+'<output id="live"></output><details><summary>বুঝিনি</summary>'+hint+'</details><button id="verify">মিলিয়ে দেখো</button><output id="feedback"></output>':first
 if(page===44)partialDerivativeExample()
 if(page>=54&&page<=59)tinyNetwork()
 if(page>=52){
 const link=document.createElement('a')
 link.href='app.html';link.target='_blank';link.rel='noopener'
 link.textContent='অক্ষর আঁকার অ্যাপ ↗'
 lesson.append(document.createElement('p'),link)
 }
 const numeric=(page>=15&&page<=33&&page!==31&&page!==32)||page>=39
 amountLabel.hidden=!numeric
 amount.oninput=()=>{x=x.map((_,i)=>Number(i<Number(amount.value)));render()}
 window.refresh=()=>{
  amount.value=sum(x)
  Array.from(grid.children).forEach((b,i)=>b.textContent=page>=2?bn(x[i]):'')
  if(page){live.textContent=read(x);feedback.textContent=''}
 }
 if(page)verify.onclick=()=>{if(check(x)){mark();feedback.textContent='✓ '+why}else feedback.textContent='আবার দেখো। '+hint}
 document.querySelector('.primary').hidden=page>0
 document.querySelector('aside small').hidden=page>0
 preset(page?start:'L')
 prev.disabled=!page;next.disabled=page===lessons.length-1
 updateProgress()
 document.title=title+' · Learn with YOU'
 window.scrollTo(0,0)
}
menu.onchange=()=>location.hash=Number(menu.value)+1
prev.onclick=()=>location.hash=page
next.onclick=()=>location.hash=page+2
saveCopy.onclick=()=>{
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify({learnYOU:[...done]})],{type:'application/json'}))
 a.download='learn-you.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
restore.onchange=async()=>{
 try{
 const file=restore.files[0];if(!file)return
 if(file.size>4096)throw Error()
 const ids=JSON.parse(await file.text()).learnYOU
 if(!Array.isArray(ids)||!ids.every(i=>Number.isInteger(i)&&i>=0&&i<72))throw Error()
 ids.forEach(i=>done.add(i));msg.textContent='যোগ হয়েছে।';updateProgress()
 }catch{msg.textContent='এই কপি পড়া যায়নি।'}restore.value=''
}
window.onhashchange=show
show()
// Optional two-input example, independent of the exercise answer.
function tinyNetwork(){
 const box=document.createElement('details')
 box.innerHTML='<summary>দুই ঘর দিয়ে নেটওয়ার্ক দেখো</summary><p>এখানে প্রথম ঘর রাঙানো, দ্বিতীয়টি খালি। লক্ষ্য L। প্রথম ওজন বাড়ালে L-এর ভাগ কী হবে?</p><label>প্রথম ওজন <input type="range" min="-3" max="3" step="0.1" value="1"></label><output></output><meter min="0" max="1" aria-label="L-এর ভাগ"></meter>'
 const slider=box.querySelector('input')
 slider.oninput=()=>{
  const w=Number(slider.value),h=Math.max(0,w),p=1/(1+Math.exp(-h))
  box.querySelector('output').innerText=[
   '১ × ('+bn(w)+') + ০ × ২ = '+bn(w),
   'ReLU রাখে '+bn(h),
   'স্কোর · L '+bn(h)+' · T ০',
   'L-এর ভাগ '+bn(100*p)+'%',
   'লস '+bn(-Math.log(p)),
   w===0?'এই বাঁকে আমরা ঢাল ০ ধরি।':'প্রথম ওজনের ঢাল '+bn(w>0?p-1:0)
  ].join('\n')
  box.querySelector('meter').value=p
 }
 if(page>=57){
 const explain=document.createElement('p')
 explain.textContent='ওজন ১ বসাও। L পায় প্রায় ০.৭৩ ভাগ। লক্ষ্য ১। তাই L স্কোরের ঢাল ০.৭৩ − ১ = −০.২৭। সক্রিয় ReLU-এর ঢাল ১, প্রথম ঘরের মানও ১। গুণ করলে প্রথম ওজনের ঢাল −০.২৭। হার ০.১ হলে নতুন ওজন প্রায় ১.০২৭। এবার ওজন ১.১ করে দেখো, লস কমল? দ্বিতীয় ঘর খালি বলে তার ওজনের ঢাল ০।'
 box.append(explain)
 }
 lesson.append(box);slider.oninput()
}
function partialDerivativeExample(){
 const box=document.createElement('details')
 box.innerHTML='<summary>দুটি ওজন থাকলে কোনটি বদলাব?</summary><p>নীলার কার্ডে দুটি ঘরেই কালি। একসঙ্গে দুই ওজন বদলালে কোনটির জন্য ভুল কমল বোঝা কঠিন। তাই দ্বিতীয় ওজন ২ রেখেই প্রথমটি নাড়ব। লক্ষ্য ৬।</p><p>প্রথম ওজন ১ হলে স্কোর ১ + ২ = ৩, লস (৩ − ৬)² = ৯। প্রথম ওজন একটু বাড়ালে লস বাড়বে না কমবে?</p><label>প্রথম ওজন <input type="range" min="0" max="6" step="0.1" value="1"></label><output></output><p>এই ঢালকে প্রথম ওজনের সাপেক্ষে আংশিক ডেরিভেটিভ বলি। দ্বিতীয় ওজনটি প্রতিবার একই রেখেছি।</p>'
 const slider=box.querySelector('input'),result=box.querySelector('output')
 slider.oninput=()=>{
  const weight=Number(slider.value),score=weight+2,error=score-6
  result.textContent='স্কোর '+bn(weight)+' + ২ = '+bn(score)+' · লস '+bn(error*error)+' · প্রথম ওজনের ঢাল '+bn(2*error)
 }
 lesson.append(box)
 slider.oninput()
}
