let owner;
try{owner=localStorage.getItem("owner");}catch(e){}
if(!owner){owner=crypto.getRandomValues(new Uint32Array(4)).join("-");try{localStorage.setItem("owner",owner);}catch(e){}}
const $=id=>document.getElementById(id);
async function call(url,opts){const r=await fetch(url,opts);if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}
async function load(){
  try{
    const items=await call(`${API_URL}?owner=${owner}`);
    $("list").replaceChildren(...items.map(t=>{
      const li=document.createElement("li"),s=document.createElement("span"),b=document.createElement("button");
      s.textContent=t.text;b.textContent="Delete";
      b.onclick=async()=>{await call(`${API_URL}?owner=${owner}&id=${t.id}`,{method:"DELETE"});load();};
      li.append(s,b);return li;}));
    $("msg").textContent=items.length?"":"No tasks yet.";
  }catch(e){$("msg").textContent="Request failed: "+e.message;}
}
$("add").onclick=async()=>{
  const text=$("text").value.trim();if(!text)return;
  try{await call(API_URL,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({owner,text})});$("text").value="";load();}
  catch(e){$("msg").textContent="Request failed: "+e.message;}
};
load();
