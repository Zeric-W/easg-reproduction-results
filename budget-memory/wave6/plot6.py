"""Rebuild the matched-trial chart from two CSVs. Requires matplotlib."""
import csv,math,sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator

def read(path):
    with path.open(encoding="utf8",newline="") as f:return list(csv.DictReader(f))
def chart(folder):
    trials=read(folder/"trials.csv")
    actions=read(folder/"requests.csv")
    seeds=sorted(set(int(t["seed"]) for t in trials))
    assert seeds and all(sum(int(t["seed"])==seed for t in trials)==2 for seed in seeds)
    lookup={(int(t['seed']),t['arm']):t for t in trials}
    colors=["#2664a4","#c65527"]
    text="#162b3d"
    quiet="#455e74"
    green="#00745b"
    bg="#f6f8fa"
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":text,
                         "axes.labelcolor":quiet,"xtick.color":quiet,"ytick.color":quiet})
    height=2.55+len(seeds)*2.22
    fig,ax=plt.subplots(len(seeds),2,figsize=(13.0,height),squeeze=False,gridspec_kw={"width_ratios":[1,1.08]})
    fig.subplots_adjust(left=.109,right=.964,bottom=.83/height,top=1-1.71/height,hspace=.57,wspace=.24)
    def intro(y,*args,**kwargs):return fig.text(.034,1-y/height,*args,va="top",**kwargs)
    intro(.22,"Banana placement    /    W4_C paired evaluation",weight="bold",fontsize=18)
    intro(.61,"Each row compares two live runs with the same seed. Time starts with the first observation. Lower gap means closer to the plate.",color=quiet,fontsize=10)
    top=1-1.095/height
    fig.text(.109,top,"Closed-loop time  (s)",weight="bold",fontsize=12,va="top")
    fig.text(ax[0,1].get_position().x0,top,"Banana to plate center  (cm)",weight="bold",fontsize=12,va="top")
    leftlegend=[Patch(color="#315c79",label="Inference"),Patch(color="#bad6e2",label="Other work"),
                Line2D([],[],ls="--",color="#995233",label="120 s target")]
    rightlegend=[Line2D([],[],color=c,lw=2.2,label=l) for c,l in zip(colors,["W4_C","With cue"])]
    rightlegend.append(Line2D([],[],lw=0,marker="D",color=colors[1],label="Cue sent"))
    for x,items in ((.107,leftlegend),(ax[0,1].get_position().x0,rightlegend)):
        fig.legend(handles=items,loc="upper left",bbox_to_anchor=(x,1-1.31/height),
                   borderaxespad=0,frameon=False,ncol=3,columnspacing=1.65,handlelength=1.6,fontsize=9)
    wall_lim=math.ceil((max(float(x["total_wall_s"]) for x in trials)+85)/60)*60
    gap_lim=max(40,10*math.ceil((max(float(x[k]) for x in actions for k in ("gap_start_cm","gap_end_cm"))+2)/10))
    for i,seed in enumerate(seeds):
        a,b=ax[i]
        for graph in (a,b):
            graph.spines[:].set_visible(False)
            graph.tick_params(length=0,pad=4,labelsize=9)
            graph.set_axisbelow(True)
            graph.set_facecolor(bg)
            graph.grid(color="#dce4ea",linewidth=.75,axis="x" if graph==a else "y")
        a.text(-.18,1.01,"Seed "+str(seed),transform=a.transAxes,weight="bold",fontsize=11,va="top")
        a.axvline(120,ls=(0,(3,2)),color="#995233",lw=1.4,zorder=3)
        a.set_xlim(0,wall_lim)
        a.xaxis.set_major_locator(MultipleLocator(60))
        a.set_ylim(-.58,1.78)
        a.set_yticks([0,1],["With cue","W4_C"])
        b.set_xlim(-.4,28.4)
        b.set_ylim(0,gap_lim)
        b.set_xticks(range(0,29,4))
        b.yaxis.set_major_locator(MultipleLocator(10 if gap_lim<=60 else 20))
        for j,arm in enumerate(("control","cue")):
            r=lookup[seed,arm]
            y=1-j
            wall=float(r["total_wall_s"])
            inf=float(r["inference_s"])
            ok=int(r['success'])
            a.barh(y,inf,.49,color="#315c79")
            a.barh(y,wall-inf,.49,left=inf,color="#bad6e2")
            a.text(wall+6,y,f"{wall:.1f} s\n"+("Placed" if ok else "Lift only" if int(r['lift']) else "No lift"),
                   fontsize=9,color=green if ok else text,weight="bold" if ok else "normal",va="center",ha="left")
            rec=[x for x in actions if int(x["seed"])==seed and x["arm"]==arm]
            xs=[0]+[int(x["step"]) for x in rec]
            gaps=[float(rec[0]["gap_start_cm"])]+[float(x["gap_end_cm"]) for x in rec]
            b.plot(xs,gaps,color=colors[j],lw=2,marker="o",ms=2.6,ls="-" if j==0 else (0,(3,1)))
            for k,x in enumerate(rec):
                if int(x["cue"]):
                    b.scatter(k,gaps[k],color=colors[j],s=60,marker="D",edgecolor="white",lw=1.0,zorder=4)
            b.scatter(xs[-1],gaps[-1],marker="o" if ok else "x",color=colors[j],s=47,zorder=5)
    ax[-1,1].set_xlabel("Completed action steps",labelpad=5)
    fig.text(.034,.14/height,"Gap uses offline telemetry only. Diamonds mark the start of a prompted step. Final points show a scored success (circle) or failure (cross).",fontsize=9,color=quiet,va="bottom")
    fig.savefig(folder/"paired.png",dpi=145,facecolor="white")
    plt.close(fig)
if __name__=="__main__":
    chart(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
