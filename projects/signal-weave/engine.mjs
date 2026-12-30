export function sample(k){
 return Array.from({length:8},(_,c)=>Array.from({length:250},(_,i)=>{
  const theta=i*2*Math.PI/250
  return (c===2?4:1)*((c%2?k:1)*Math.sin(10*theta)+.5*Math.cos((13+c)*theta))
 }))
}
export function covariance(data,normalize){
 const x=data.map(row=>{
  const avg=row.reduce((a,b)=>a+b,0)/row.length
  return row.map(v=>v-avg)
 })
 const dot=(a,b)=>a.reduce((v,n,i)=>v+n*b[i],0)/a.length
 return x.map(a=>x.map(b=>dot(a,b)/(normalize?Math.sqrt(dot(a,a)*dot(b,b))||1:1)))
}
