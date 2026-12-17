// Exploratory in-memory V8 trial, 17 Dec 2026. Reconstructed call wrapper.
const L=100000; const counts=new Uint32Array(L+1), small=new Uint32Array(L+1),depth=new Uint32Array(L+1), u=[], out=[];
for(let n=1;n<=L;n++){
 if(n<=2 || counts[n]===1){
  if(n>2) depth[n]=depth[n-small[n]]+1;
  for(let t of u){if(t+n>L) break; counts[n+t]++; small[n+t]=t;}
  u.push(n);
 }
 if([1000,10000,100000].includes(n)){let block=u.filter(x=>2*x>n);
  out.push([n,u.length,Math.max(...block.map(x=>depth[x])),Math.max(...block.map(x=>depth[x]/x)),Math.min(...block.map(x=>depth[x]/x))]);}
}
console.log(JSON.stringify(out));
