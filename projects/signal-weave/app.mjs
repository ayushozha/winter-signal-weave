import * as model from './engine.mjs'
const $=q=>document.querySelector(q)
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
function download(data){
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}))
  a.download='signal-weave.json'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}
let normalized=false,data
function draw(){
 const names=['Fz','C3','Cz','C4','PO7','Pz','PO8','Oz']
 data=model.covariance(model.sample(+$('#coupling').value),normalized)
 const scale=Math.max(...data.flat().map(Math.abs))
 $('#span').textContent='± '+scale.toFixed(2)
 $('#title').textContent=normalized?'Correlation':'Covariance'
 $('#mode').textContent=normalized?'Show raw covariance':'Normalize channels'
 const label=s=>'<span>'+s+'</span>'
 $('#grid').innerHTML=label('')+names.map(label).join('')+data.map((row,i)=>label(names[i])+row.map(v=>{
  const a=Math.sqrt(Math.abs(v/scale))
  const color=v<0?'103,197,249':'255,169,127'
  return '<span style="background:rgba('+color+','+a+');color:'+(a>.55?'#121529':'#fff')+'">'+v.toFixed(1)+'</span>'
 }).join('')).join('')
}
$('#mode').onclick=()=>{normalized=!normalized;draw()}
$('#coupling').onchange=draw
$('#download').onclick=()=>download({normalized,data})
draw()
