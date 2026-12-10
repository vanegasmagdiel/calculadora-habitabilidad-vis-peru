from pathlib import Path
from collections import Counter
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as Curve
from matplotlib.patches import PathPatch, Rectangle

base=Path(__file__).resolve().parent
(base/'figuras').mkdir(exist_ok=True)
rows=list(csv.DictReader((base/'evidencia_documental.csv').open(encoding='utf-8', newline='')))
dims={
 'Espacio y privacidad':'area occ priv',
 'Confort y salubridad':'temp light air noise',
 'Servicios y operación':'waterh service waste',
 'Entorno y equipamientos':'park parkt school health bus cap',
 'Dignidad y asequibilidad':'burden tenure culture',
 'Comunidad y continuidad':'shared voice upkeep'
}
lookup={key:d for d,keys in dims.items() for key in keys.split()}
assert len(rows)==len({(r['caso'],r['metrica_id']) for r in rows})==88
assert Counter(r['estado'] for r in rows)=={'P':35,'SD':53}

def sankey(groups, group_key, filename, lefthead):
    counts=Counter((group_key(r),r['estado']) for r in rows)
    fig,ax=plt.subplots(figsize=(11,5.3))
    fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
    ax.set(xlim=(0,110),ylim=(0,106));ax.axis('off')
    ink='#152B42'; navy='#26465F'; colors={'P':'#007C78','SD':'#AA492B'}
    ax.text(3,99,lefthead,weight='bold',size=12,color=ink)
    ax.text(84,99,'Estado de la evidencia',weight='bold',size=12,color=ink)
    sx,tx=31,82
    s=.78
    offsets={'P':93,'SD':93-35*s-5}
    y=93
    for g in groups:
        n=sum(counts[g,k] for k in colors); height=n*s
        ax.add_patch(Rectangle((sx-1,y-height),1,height,color=navy))
        ax.text(sx-2,y-height/2,g,ha='right',va='center',weight='bold',size=10.5,color=ink)
        ax.text(sx-2,y-height/2-2.8,f'{n} celdas',ha='right',va='center',size=8,color=navy)
        top=y
        for state,color in colors.items():
            val=counts[g,state]
            if not val: continue
            h=val*s; dest=offsets[state]
            v=[(sx,top),(49,top),(64,dest),(tx,dest),(tx,dest-h),(64,dest-h),(49,top-h),(sx,top-h),(sx,top)]
            ax.add_patch(PathPatch(Curve(v,[1,4,4,4,2,4,4,4,79]),facecolor=color,alpha=.36,edgecolor='white',linewidth=.45))
            ax.text(sx+1,top-h/2,str(val),va='center',size=8,weight='bold',color=ink)
            top-=h;offsets[state]-=h
        y-=height+3
    for state,top,n,label in [('P',93,35,'Antecedente parcial'),('SD',93-35*s-5,53,'Evidencia insuficiente')]:
        ax.add_patch(Rectangle((tx,top-n*s),1,n*s,color=colors[state]))
        ax.text(84,top-n*s/2,f'{state} · {n} celdas\n{label}',va='center',size=11,color=ink,weight='bold',linespacing=1.45)
    ax.plot([3,107],[8,8],color='#d5dfe5',lw=1)
    ax.text(3,4,'88 celdas caso–métrica   /   D · dato directamente utilizable: 0',color=ink,size=10,weight='bold',va='center')
    for ext in ('png','pdf'):
        fig.savefig(base/'figuras'/f'{filename}.{ext}',dpi=300,facecolor='white')
    plt.close(fig)
    
sankey(['PREVI','Huaycán','Collique','Wasiymi'],lambda r:r['caso'],'Sankey_casos','Casos documentados')
sankey(dims,lambda r:lookup[r['metrica_id']],'Sankey_dimensiones','Dimensiones de habitabilidad')
