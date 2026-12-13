const NS="http://www.w3.org/2000/svg";
const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const el=(t,a={},p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const fmt=(v,d=1)=>v.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});
const tip=document.getElementById("tip");
function showTip(host,html,x,y){tip.innerHTML=html;tip.style.opacity=1;const r=host.getBoundingClientRect();let L=r.left+window.scrollX+x+14,T=r.top+window.scrollY+y-10;const w=tip.offsetWidth;if(L+w>window.scrollX+document.documentElement.clientWidth-8)L=r.left+window.scrollX+x-w-14;tip.style.left=L+"px";tip.style.top=T+"px"}
function hideTip(){tip.style.opacity=0}
function nice(max){const p=Math.pow(10,Math.floor(Math.log10(max)));for(const m of[1,1.2,1.5,2,2.5,3,4,5,6,8,10])if(m*p>=max-1e-9)return m*p;return 10*p}
function ticks(max,n=5){const step=nice(max/n);const out=[];for(let v=0;v<=max+1e-9;v+=step)out.push(+v.toFixed(6));return out}
function table(id,head,rows){const t=document.getElementById(id);t.innerHTML="<thead><tr>"+head.map(h=>`<th scope="col">${h}</th>`).join("")+"</tr></thead><tbody>"+rows.map(r=>"<tr>"+r.map(c=>`<td>${c}</td>`).join("")+"</tr>").join("")+"</tbody>"}

