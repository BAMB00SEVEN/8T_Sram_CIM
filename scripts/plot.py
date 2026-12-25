"""Regenerate nominal figures from ngspice wrdata files, e.g. python scripts/plot.py runs/study/base."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from run import wrdata
import numpy as np

folder=Path(sys.argv[1])
dest=folder/'figures'
dest.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
    'axes.labelcolor':'#193652','text.color':'#193652','axes.titleweight':'bold',
    'axes.titlelocation':'left','axes.titlepad':10,'axes.grid':True,'grid.alpha':.16,
    'axes.prop_cycle':matplotlib.cycler(color=['#0b7975','#243f70','#db682c','#8f4a88'])})
def wave(k,test):return wrdata(folder/'nom'/k/test/'wave.dat')
def save(name):
    plt.savefig(dest/(name+'.png'),dpi=200,bbox_inches='tight',pad_inches=.13)
    plt.close()
fig,axes=plt.subplots(1,3,figsize=(10.6,3.45),layout='constrained')
for ax,k in zip(axes,['6T','8T','8T_PL']):
    w=wave(k,'read')
    x,l,r=w['x'],w['left'],w['right']
    ax.plot(x,l); ax.plot(r,x)
    u=x-l
    u2=(r-x)[::-1]
    z=np.interp(u,u2,(r+x)[::-1])
    gap=(x+l-z)/2
    i=gap.argmax()
    d=gap[i]
    ax.add_patch(plt.Rectangle((x[i]-d,l[i]-d),d,d,facecolor='#f7cfa6',alpha=.6,edgecolor='#c45721'))
    ax.set(xlim=(0,1.8),ylim=(0,1.8),xlabel='Q (V)',ylabel='QB (V)',aspect='equal')
    ax.set_title(f'{k}   /   {d*1e3:.1f} mV')
save('butterfly')
fig,axes=plt.subplots(3,1,figsize=(10.4,5.1),layout='constrained',sharex=True)
for ax,k,lines in zip(axes,['6T','6T','8T_PL'],[['wr','rd'],['q','b','bl','bb'],['q','b','rb']]):
    w=wave(k,'cycle')
    for line in lines: ax.plot(1e9*w['time'],w[line],label={'b':'QB','bb':'BLB','rb':'RBL'}.get(line,line.upper()),lw=1.6)
    ax.set(ylabel='V',xlim=(0,20),ylim=(-.12,2.04),xticks=range(21))
    ax.legend(loc='upper left',bbox_to_anchor=(1.005,1),frameon=False)
    ax.set_title('Write and read strobes' if ax==axes[0] else k)
axes[-1].set_xlabel('Time (ns)')
save('cycle')
fig,axes=plt.subplots(1,2,figsize=(10.4,3.3),layout='constrained',sharey=True)
for ax,mode in zip(axes,['cim_or','cim_and']):
    for bits in ['00','01','10','11']:
        w=wave('8T_PL',mode+bits)
        ax.plot(1e9*w['time'],w['rb'],label=bits,ls='--' if bits=='10' else '-')
    ax.axvspan(4.5,4.9,alpha=.12,color='#126052')
    ax.set(xlabel='Time (ns)',xlim=(1.8,5.9),ylabel='RBL (V)')
    ax.set_title('OR   /   true operands' if mode=='cim_or' else 'AND   /   complemented operands')
    ax.legend(loc='upper center',ncol=2,frameon=False)
save('rbl')
