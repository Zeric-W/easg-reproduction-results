"""Create a self-contained local decision viewer from verified, numeric evidence."""
from audit_run import BASE, read, verify
import json

TEMPLATE="""<!doctype html>
<html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'">
<title>EASG · 逐轮预算与执行结果</title>
<style>
:root{color-scheme:light;--ink:#172e3a;--slate:#486071;--line:#d6dfdf;--high:#186a87;--low:#23987d;--err:#bb452f}
*{box-sizing:border-box}body{font-family:system-ui,"Noto Sans CJK SC",sans-serif;background:#f4f6f5;color:var(--ink);margin:0;font-size:15px;font-variant-numeric:tabular-nums}
main{max-width:1100px;margin:auto;padding:38px 28px}h1{margin:5px 0 12px;font-size:clamp(24px,4vw,34px);letter-spacing:-1px}
.label{letter-spacing:2px;font-size:12px;font-weight:700;color:var(--high)}p{margin:8px 0;line-height:1.7;color:var(--slate)}
nav,.legend,.heads,.detail,.row{display:flex;align-items:center;gap:15px;flex-wrap:wrap}
nav{margin:22px 0;gap:24px}select{background:white;border:1px solid #bbc9cd;border-radius:6px;margin-left:9px;padding:7px 10px;color:var(--ink);font-size:15px}
section{background:white;border:1px solid var(--line);border-radius:10px;padding:21px 23px;margin:15px 0 20px}
.legend{font-size:13px;color:var(--slate);gap:20px}.legend b:before{content:"";display:inline-block;width:11px;height:11px;margin-right:7px;border-radius:2px;background:var(--high)}
.legend b:nth-child(2):before{background:var(--low)}.legend b:nth-child(3):before{background:var(--err);border-radius:50%}
.heads{justify-content:space-between;font-size:14px;gap:10px}.heads strong{font-size:18px}.ok{color:#087255}.err{color:var(--err)}
.row{flex-wrap:nowrap;margin:17px 0 6px;gap:6px}
.axis{width:31px;position:relative;font-size:12px;color:var(--slate);height:100px}.axis span{position:absolute;right:2px;transform:translateY(-50%)}
.plot{height:100px;flex:1;display:grid;grid-template-columns:repeat(28,minmax(0,1fr));background:linear-gradient(to bottom,#dde5e8 1px,transparent 1px) 0 0/100% 50%;border-bottom:1px solid var(--line)}
.bar{position:relative;cursor:pointer;border:none;background:transparent;padding:0;min-width:0;color:var(--slate);font-size:12px}
.bar .v{position:absolute;left:15%;width:70%;bottom:0;border-radius:2px 2px 0 0;background:var(--high)}.bar.low .v{background:var(--low)}
.bar .cap{position:absolute;left:15%;width:70%;border-top:2px solid var(--ink)}.bar .dot{background:var(--err);width:8px;height:8px;position:absolute;bottom:-13px;left:calc(50% - 4px);border-radius:100%}
.bar .num{position:absolute;top:115%;left:0;width:100%;text-align:center}
.bar:hover,.bar[aria-pressed=true]{background:#e3eff0;outline:1px solid #476a7f}.bar:focus-visible{outline:3px solid #8734aa}
.detail{margin-top:47px;background:#f3f7f7;padding:12px;border-radius:6px;font-size:14px;gap:9px 20px;line-height:1.65}
.detail b{font-size:15px}small{color:var(--slate);line-height:1.8;display:block}
@media(max-width:600px){main{padding:20px 10px}section{padding:14px 9px}.heads strong{font-size:15px}.legend,nav,.heads{gap:10px}.bar .num{font-size:10px}.bar:nth-child(even) .num{visibility:hidden}.bar .dot{width:6px;height:6px;left:calc(50% - 3px)}}
</style>
<main>
<div class="label">EASG &nbsp; / &nbsp; QWEN 3.8 · 27B &nbsp; / &nbsp; 2026.12.16</div>
<h1>哪些回合需要更多思考？</h1>
<p>选定任务和种子后，比较四种策略。点选柱形或用左右键查看每一步的触发条件、实际开销和动作执行结果。</p>
<nav><label>任务<select id="task"><option value="1.2.1">合上笔记本</option><option value="1.1.2">拾起方块</option></select></label>
<label>种子<select id="seed"><option>42</option><option>1042</option></select></label></nav>
<div class="legend"><b>高预算 512</b><b>常规预算 192</b><b>执行错误</b><span>柱高为实际思考 token，横线为上限</span></div>
<div id="charts"></div>
<small>每条轨迹独立生成，步号相同也可能处于不同物理状态。条件名中的数字是图像宽度。视觉 token 按本次请求的累计三视图历史计，含已缓存前缀。固定组同时记录假设应用自适应策略时会触发的事件。总耗时从进入决策循环到终止，包含仿真和推理。</small>
</main>
<script type="application/json" id="data">__DATA__</script><script>
const el=id=>document.getElementById(id);
const data=JSON.parse(el('data').textContent);
const reasons={initial:'首次观测',execution_error:'上一步执行错误',missing_action:'缺少上一步动作',unknown_depth:'深度不可用',near_entry:'进入近距离',opening_change:'开度变化',partial_closure:'部分闭合',repeated_stationary:'连续静止'};
const order=['fixed640','adaptive640','fixed512','adaptive512'];
const fixed=n=>Number(n).toFixed(2);
let view=[],index=0;
function choose(step,focusMode){
  index=step;
  for(const {r,seq} of view){
    const box=el('detail'+r.mode),x=seq[step];
    for(let j=0;j<seq.length;j++)el(r.mode+j).setAttribute('aria-pressed',String(step===j));
    if(!x){box.textContent='第 '+(step+1)+' 步前该局已结束。';continue}
    let events=x.events.map(e=>reasons[e]).join('、')||'常规动作';
    if(r.mode.startsWith('fixed'))events='固定预算，观测事件为'+events;
    box.innerHTML='<b>第 '+(step+1)+' 步</b><span>'+events+'</span><span>思考 '+x.reasoning_tokens+' / '+x.budget+'</span><span>视觉 '+x.visual_tokens+'</span><span>推理 '+fixed(x.inference_s)+' s</span><span class="'+(x.error?'err':'')+'">'+(x.error?'执行错误':x.action[0]==='1'?'模型宣布结束':'无执行错误')+'</span>';
    if(r.mode===focusMode)el(r.mode+step).focus();
  }
}
function render(){
  const task=el('task').value, seed=Number(el('seed').value);
  view=data.filter(x=>x.r.task===task&&x.r.seed===seed).sort((a,b)=>order.indexOf(a.r.mode)-order.indexOf(b.r.mode));
  el('charts').innerHTML=view.map(({r,seq})=>{
    const width=r.mode.slice(-3),name=(r.mode.startsWith('fixed')?'固定':'自适应')+' · '+width+'×'+(width==='640'?480:384);
    const result=r.task==='1.2.1'?'盖角 '+Math.abs(r.angle_deg).toFixed(2)+'° · '+(r.lid_contact?'已记录接触':'未记录接触'):'离桌间隙 '+fixed(r.clearance_m*1000)+' mm · 夹持 '+fixed(r.hold_s)+' s';
    const bars=seq.map((x,i)=>'<button class="bar '+(x.budget===192?'low':'')+'" id="'+r.mode+i+'" aria-label="'+name+' 第 '+(i+1)+' 步，思考 '+x.reasoning_tokens+' 个 token"><span class="v" style="height:'+100*x.reasoning_tokens/512+'%"></span><span class="cap" style="bottom:'+100*x.budget/512+'%"></span>'+(x.error?'<i class="dot"></i>':'')+'<span class="num">'+(i+1)+'</span></button>').join('');
    return '<section><div class="heads"><strong>'+name+'</strong><b class="'+(r.success?'ok':'err')+'">'+(r.success?'成功':'失败')+' · '+result+'</b><span>'+r.turns+' 步 · '+r.errors+' 次错误</span><span>每步思考 '+r.reasoning_per_step.toFixed(1)+'</span><span>总计 '+fixed(r.wall_s)+' s</span></div><div class="row"><div class="axis"><span style="top:0">512</span><span style="top:50%">256</span><span style="top:100%">0</span></div><div class="plot">'+bars+'</div></div><div class="detail" id="detail'+r.mode+'" aria-live="polite"></div></section>';
  }).join('');
  for(const {r,seq} of view)seq.forEach((x,i)=>{
    const b=el(r.mode+i);
    b.onclick=()=>choose(i);
    b.onkeydown=e=>{
      if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
        e.preventDefault();
        choose(Math.max(0,Math.min(seq.length-1,i+(e.key==='ArrowLeft'?-1:1))),r.mode);
      }
    }
  });
  choose(0);
}
el('seed').onchange=el('task').onchange=render;
render();
</script></html>"""
if __name__=="__main__":
    items = read(BASE/"evidence.json")
    data=[]
    for item in items:
        r=verify(item)
        seq=[{k:v[k] for k in ("budget","reasoning_tokens","events","visual_tokens","inference_s","error","action")} for v in item["steps"]]
        data.append(dict(r=r,seq=seq))
    assert len(data)==16
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    (BASE/"index.html").write_text(TEMPLATE.replace("__DATA__",payload))
