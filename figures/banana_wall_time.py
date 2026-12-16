"""Plot matched banana episodes from the latest complete cross-wave CSV."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

OUT = Path(__file__).resolve().parent
speed = OUT.parent/'speed_study_20261216'
wave = 5 if (speed/'wave5/all_trials.csv').is_file() else 4
with (speed/f'wave{wave}/all_trials.csv').open(encoding='utf-8-sig') as f:
    trials = {(r['condition'][:4], int(r['seed'])): r for r in csv.DictReader(f) if r['condition'].startswith(('W3_C','W4_','W5_'))}
labels = {'W3_C':'W3 C   Adaptive', 'W4_A':'W4 A   Carry 512', 'W4_B':'W4 B   Carry 640', 'W4_C':'W4 C   Fast approach',
          'W5_A':'W5 A   Verify', 'W5_B':'W5 B   Taper', 'W5_C':'W5 C   Taper, 10 cm'}
policies = [name for name in labels if (name,42) in trials]
navy,blue,sky,red,teal,muted='#152940','#2567A4','#B7D7EC','#A6412F','#006D57','#476078'
fig,axes=plt.subplots(1,3,figsize=(14,2.8+0.55*len(policies)),sharey=True)
fig.subplots_adjust(left=0.177,right=0.986,bottom=0.95/(2.8+0.55*len(policies)),top=1-1.38/(2.8+0.55*len(policies)),wspace=.085)
fig.text(.025,.95,'Banana placement   /   Matched episodes',fontsize=19,color=navy,weight='bold',va='top')
note = 'Only W5 C permits steps longer than 6 cm.' if wave==5 else 'All policies use a 6 cm translation limit.'
fig.text(.025,.95-.39/fig.get_figheight(),'Closed-loop wall time in seconds. Each row is one policy. ' + note,fontsize=11,color=muted,va='top')
limit = max(335, max(float(r['total_wall_s']) for r in trials.values())+62)
for ax,seed in zip(axes,(42,1042,2042)):
    ax.set_title('Seed '+str(seed),loc='left',fontsize=12,color=navy,pad=12,weight='bold')
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#E4E9EF',linewidth=.75)
    for y,key in enumerate(policies):
        r=trials[key,seed]
        model,other,wall=(float(r[k]) for k in ['inference_s','sim_wall_s','total_wall_s'])
        ok=int(r['success'])
        ax.barh(y,model,.49,color=blue)
        ax.barh(y,other,.49,left=model,color=sky)
        ax.text(wall+(10 if ok else 6),y,f'{wall:.0f}',ha='left',va='center',fontsize=10,color=teal if ok else navy,weight='bold' if ok else 'normal')
        if ok:ax.scatter(wall,y,color=teal,s=74,edgecolor='white',linewidth=1.2,zorder=4,marker='D')
        if y in (0,3) and y<len(policies)-1:ax.axhline(y+.5,linewidth=.8,color='#CBDAE8')
    ax.axvline(120,ls=(0,(3,2)),lw=1.6,color=red,zorder=3)
    ax.set_xlim(0,limit)
    ax.set_ylim(len(policies)-.45,-.55)
    ax.set_yticks(range(len(policies)),[labels[t] for t in policies])
    ax.xaxis.set_major_locator(MultipleLocator(60))
    ax.tick_params(length=0,pad=8,labelsize=10,colors=muted)
    for tick in ax.get_xticklabels():
        if tick.get_text()=='120':tick.set_color(red)
    for spine in ax.spines.values():spine.set_visible(False)
fig.legend(handles=[Patch(facecolor=blue,label='Inference'),Patch(facecolor=sky,label='Simulator and other work'),
  Line2D([],[],color=red,lw=1.6,ls='--',label='120 s target'),
  Line2D([],[],color=teal,marker='D',ls='',label='Scored success')],loc='lower left',bbox_to_anchor=(.165,.02),ncol=4,frameon=False,fontsize=10,labelcolor=navy)
fig.savefig(OUT/'banana_wall_time.png',dpi=140,facecolor='white')
