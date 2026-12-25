from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
with Path(sys.argv[1]).open() as f:
    cols=f.readline().lower().split()
    w=dict(zip(cols,zip(*(list(map(float,l.split())) for l in f if l.strip()))))
t=[s*1e9 for s in w['time']]
fig,axs=plt.subplots(3,1,figsize=(11.5,6.2),sharex=True,layout='constrained')
for a,names in zip(axs,[['wl','pcb'],['q','qb'],['bl','blb']]):
    for k,color in zip(names,['#006f71','#c35120']):
        a.plot(t,w['v('+k+')'],label=k.upper(),lw=1.9,color=color)
    for x in [1.5,6,11.5,16]: a.axvspan(x,x+1.95,color='#637ca4',alpha=.10)
    a.set(xlim=(0,20),ylim=(-.15,2.15),yticks=[0,.9,1.8],ylabel='Voltage (V)',xticks=list(range(21)))
    a.spines[['right','top']].set_visible(False)
    a.grid(alpha=.15)
    a.legend(loc='center left',bbox_to_anchor=(1,0.5),frameon=False)
for x,s in [(2.5,'Write 1'),(7,'Read 1'),(12.5,'Write 0'),(17,'Read 0')]:
    axs[0].text(x,2.02,s,ha='center',fontsize=10,color='#17314c',weight='bold')
axs[-1].set_xlabel('Time (ns)')
fig.suptitle('6T SRAM    /    1.8 V, 27 °C, 20 fF per bitline',fontweight='bold',color='#17314c')
fig.savefig('waveforms.png',dpi=150)
