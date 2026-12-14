export function inspect(head){
 if(!Array.isArray(head)||head.length!==4||head.some(x=>!Number.isInteger(x)||x<0||x>3))throw Error('Choose four source indices from 0 to 3.');
 const counts=[0,0,0,0];head.forEach(x=>counts[x]++);
 const covariance=head.map(a=>head.map(b=>Number(a===b)));
 return {head:[...head],counts,missing:counts.map((n,i)=>n===0?i:null).filter(x=>x!==null),reused:counts.map((n,i)=>n>1?i:null).filter(x=>x!==null),valid:counts.every(n=>n===1),covariance,errorSquared:counts.reduce((s,n)=>s+n*(n-1),0)};
}
