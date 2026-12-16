// Exercise the offline viewer without a web server, browser, or dependencies.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';
const filename = process.argv[2] || 'index.html';
const doc=readFileSync(new URL(filename,import.meta.url),'utf8');
const nodes = new Map();
class Node {
    constructor(id){this.id=id;this.attrs={};this.value='';this._html='';this._text=''}
    set innerHTML(v){
        this._html=v;this._text='';
        if(this.id==='charts'){
            for(const k of [...nodes.keys()])if(!['task','seed','charts','data'].includes(k))nodes.delete(k);
            for(const [_,id] of v.matchAll(/id="([^"]+)"/g)){assert(!nodes.has(id)); nodes.set(id,new Node(id))}
        }
    }
    get innerHTML(){return this._html}
    set textContent(v){this._text=v;this._html=''}
    get textContent(){return this._text}
    setAttribute(x,y){this.attrs[x]=y}
    focus(){this.focused=true}
}
for(const id of ['task','seed','data','charts'])nodes.set(id,new Node(id));
const get=id=>nodes.get(id);
get("data").textContent=doc.match(/type="application\/json" id="data">([\s\S]*?)<\/script>/)[1];
const items=JSON.parse(get("data").textContent);
assert(filename==='preview.html'||items.length===16);
get("task").value='1.2.1';get("seed").value='42';
runInNewContext(doc.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{getElementById:get}});
let steps=0;
for (const task of ["1.1.2","1.2.1"]) for (const seed of [42,1042]) {
    get('task').value=task; get('task').onchange();
    get('seed').value=String(seed); get('seed').onchange();
    const active=items.filter(x=>x.r.task===task && x.r.seed===seed);
    assert.equal((get('charts').innerHTML.match(/<section>/g)||[]).length,active.length);
    for(const {r,seq} of active){
        for(let i=0;i<seq.length;i++){
            const b=get(r.mode+i),x=seq[i];
            b.onclick();
            assert.equal(b.attrs['aria-pressed'],'true');
            for(const alt of active) {
                const box=get('detail'+alt.r.mode);
                if(i>=alt.seq.length)assert(box.textContent.includes("已结束"));
                else assert(box.innerHTML.includes("第 "+(i+1)+" 步"));
            }
            const html=get('detail'+r.mode).innerHTML;
            assert(html.includes(x.reasoning_tokens+' / '+x.budget));
            assert(!html.includes("undefined"));
            assert(html.includes("视觉 "+x.visual_tokens));
            if(x.error)assert(html.includes("执行错误"));
            b.onkeydown({key:'ArrowRight',preventDefault(){}});
            assert.equal(get(r.mode+Math.min(i+1,seq.length-1)).attrs['aria-pressed'],'true');
            b.onkeydown({key:'ArrowLeft',preventDefault(){}});
            assert.equal(get(r.mode+Math.max(i-1,0)).attrs['aria-pressed'],'true');
            steps++;
        }
    }
}
console.log("PASS viewer logic:",items.length,"episodes,",steps,"step buttons, comparison details and keyboard navigation.");
