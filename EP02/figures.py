#!/usr/bin/env python3
"""Diagramas conceituais originais do EP 02; nenhuma figura consiste em dado quantitativo."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

BASE=Path(__file__).resolve().parent
NAVY="#203943"; TEAL="#427A77"; BG="#F2EEE4"; GRID="#E4DCCB"; LIGHT="#E2EAE4"; WHITE="#FCFAF5"; GOLD="#B8823E"; MUTED="#54616B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":14})

def card(ax,x,y,w,h,label,fill=LIGHT,edge=TEAL,size=15):
    box=FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0.035,rounding_size=0.12",
                       linewidth=1.7,facecolor=fill,edgecolor=edge,zorder=3)
    ax.add_patch(box); ax.text(x,y,label,ha="center",va="center",weight="bold",fontsize=size,color=NAVY,zorder=4,linespacing=1.25)
def arrow(ax,a,b,style="-|>",color=TEAL,rad=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle=style,mutation_scale=15,linewidth=1.6,
                                 color=color,connectionstyle=f"arc3,rad={rad}",zorder=2))
def node_line(ax,a,b):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=TEAL,lw=1.55,zorder=1)
def render(spec,path):
    kind=spec["tipo"]; labels=spec["rotulos"]
    fig,ax=plt.subplots(figsize=(10,6),dpi=120)
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
    ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect("equal"); ax.axis("off")
    for x in [i*.4 for i in range(1,25)]: ax.plot([x,x],[.25,5.75],color=GRID,lw=.47,zorder=0)
    for y in [i*.4 for i in range(1,15)]: ax.plot([.25,9.75],[y,y],color=GRID,lw=.47,zorder=0)
    if kind=="flow":
        x=[1.95,5,8.05]
        for i in range(2):arrow(ax,(x[i]+1.15,3),(x[i+1]-1.15,3))
        for xx,l in zip(x,labels):card(ax,xx,3,2.28,1.55,l,size=14)
    elif kind=="fork":
        pos=[(5,4.55),(2.65,1.75),(7.35,1.75)]
        for target in pos[1:]:arrow(ax,(5,3.92),(target[0],2.42))
        for i,(posi,l) in enumerate(zip(pos,labels)):card(ax,*posi,3.3,1.3,l,size=14,fill=LIGHT if i==0 else WHITE)
    elif kind=="hub":
        pts=[(5,3),(2.28,4.65),(7.72,4.65),(2.28,1.35),(7.72,1.35)]
        for p in pts[1:]:node_line(ax,pts[0],p)
        for i,(p,l) in enumerate(zip(pts,labels)):
            card(ax,*p,2.75 if i else 2.6,1.12 if i else 1.4,l,fill=LIGHT if i==0 else WHITE,size=14)
    elif kind=="triangle":
        pts=[(5,4.65),(2.35,1.38),(7.65,1.38)]
        for i in range(3):node_line(ax,pts[i],pts[(i+1)%3])
        for p,l in zip(pts,labels):card(ax,*p,2.9,1.25,l,size=14)
    elif kind=="cycle":
        pts=[(5,4.8),(7.8,3),(5,1.2),(2.2,3)]
        for i in range(4):arrow(ax,pts[i],pts[(i+1)%4],rad=-.23)
        for p,l in zip(pts,labels):card(ax,*p,2.75,1.12,l,size=14)
    elif kind=="timeline":
        pts=[1.9,5,8.1]
        ax.plot([1.1,8.9],[3.15,3.15],color=TEAL,lw=2,zorder=2)
        for i,x in enumerate(pts):
            ax.add_patch(Circle((x,3.15),.13,facecolor=GOLD,edgecolor=NAVY,zorder=3))
            card(ax,x,4.25,2.5,.8,labels[2*i],size=16)
            ax.text(x,2.12,labels[2*i+1],ha="center",va="center",color=NAVY,fontsize=15,weight="bold",wrap=True)
    elif kind=="compare":
        for j,(name,work) in enumerate(zip(labels[:2],[5,4])):
            y=4.05-j*1.75
            ax.text(.55,y,name,ha="left",va="center",color=NAVY,fontsize=13,weight="bold")
            for i in range(7):
                x=3.3+i*.84
                card(ax,x,y,.70,.78,str(i+1),fill=LIGHT if i<work else WHITE,edge=TEAL if i<work else GOLD,size=13)
        for x,label,fill,edge in [(3.3,labels[2],LIGHT,TEAL),(6.0,labels[3],WHITE,GOLD)]:
            card(ax,x,1.05,.52,.45,"",fill=fill,edge=edge)
            ax.text(x+.4,1.05,label,ha="left",va="center",fontsize=12,color=MUTED)
    elif kind=="split":
        for j,x in enumerate([2.6,7.4]):
            card(ax,x,4.25,4.05,1.02,labels[j],fill=LIGHT,size=14)
            arrow(ax,(x,3.7),(x,2.92))
            body=labels[j+2]
            if ", " in body:body=body.replace(", ",",\n")
            card(ax,x,2.05,4.05,1.55,body,fill=WHITE,size=14)
    elif kind=="stack":
        for i,l in enumerate(labels):card(ax,5,4.9-i*1.18,7.25,.84,l,fill=LIGHT if i%2==0 else WHITE,size=15)
    else: raise ValueError(kind)
    fig.savefig(path,dpi=120,facecolor=BG)
    plt.close(fig)

def main():
    d=json.loads((BASE/"documento.json").read_text(encoding="utf-8"))
    (BASE/"figures").mkdir(exist_ok=True)
    render(d["diagrama_capa"],BASE/d["figura_capa"])
    for ch in d["capitulos"]:render(ch["diagrama"],BASE/ch["figura"])
if __name__=="__main__": main()
