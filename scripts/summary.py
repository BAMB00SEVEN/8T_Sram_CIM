"""Reduce passing, complete matched groups. Percentages are positive for improvement."""
import csv, sys
from pathlib import Path
from statistics import mean
from collections import defaultdict

def summarize(folder):
    groups=defaultdict(list)
    with (folder/'metrics.csv').open(newline='') as source:
        rows=list(csv.DictReader(source))
    for r in rows: groups[(r['point'],r['cell'])].append(r)
    out=[]
    for (point,k),records in groups.items():
        modes=['near_and','near_or']+([] if k.startswith('6T') else ['cim_and','cim_or'])
        by={(r['test'],r['bits']):r for r in records}
        if not all(r['passed']=='True' for r in records) or len(records)!=len(by) or len(by)!=5+4*len(modes):
            print('Incomplete or failed, excluded:',point,k)
            continue
        cycle=by['cycle','']
        group={key:cycle[key] for key in ('point','corner','VDD','temp_C','load_fF','cell')}
        def pair(prefix,units): return [float(cycle[f'{prefix}{d}_{units}']) for d in '01']
        p0,p1=[float(by['leak',d]['P_pW']) for d in '01']
        group.update(P0_pW=p0,P1_pW=p1,standby_pW=(p0+p1)/2,hold_mV=float(by['hold','']['SNM_mV']),
            read_mV=float(by['read','']['SNM_mV']),disturb_mV=max(pair('disturb','mV')),
            write_ps=max(pair('write','ps')),drop1_ps=float(cycle['drop1_ps']),
            read_fJ=mean(pair('Eread','fJ')),write_fJ=mean(pair('Ewrite','fJ')))
        for mode in modes:
            rr=[by[mode,b] for b in ('00','01','10','11')]
            energy=mean(float(r['E_fJ']) for r in rr)
            delay=max(float(r['delay_ps']) for r in rr if r['delay_ps'])
            group[mode+'_fJ']=energy
            group[mode+'_uW']=energy/8
            group[mode+'_ps']=delay
            group[mode+'_EDP_fJ_ps']=energy*delay
            group[mode+'_min_margin_mV']=1000*min(
                (float(r['Vout_V']) if r['expected']=='1' else float(r['VDD'])-float(r['Vout_V']))
                -.5*float(r['VDD']) for r in rr)
        out.append(group)
    def write(name,records):
        with (folder/name).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in records for k in r)))
            writer.writeheader()
            writer.writerows(records)
    write('summary.csv',out)
    comps=[]
    for a in out:
        for b in out:
            if a['point']!=b['point'] or a==b: continue
            if (a['cell'],b['cell']) not in [('6T','8T'),('6T','6T_P'),('6T','8T_PL'),
                                             ('8T','8T_PL'),('6T_P','8T_PL')]: continue
            row=dict(point=a['point'],baseline=a['cell'],candidate=b['cell'])
            for key,x in a.items():
                if key not in b or not isinstance(x,float) or x<=0 or 'margin' in key: continue
                row[key+'_gain_pct']=(b[key]/x-1)*100*(1 if key in ('hold_mV','read_mV') else -1)
            comps.append(row)
        for op in ('and','or'):
            if 'cim_'+op+'_fJ' in a:
                row=dict(point=a['point'],baseline=a['cell']+'_near_'+op,candidate=a['cell']+'_cim_'+op)
                for unit in ('fJ','ps','EDP_fJ_ps'):
                    row[unit+'_gain_pct']=100*(1-a[f'cim_{op}_{unit}']/a[f'near_{op}_{unit}'])
                comps.append(row)
    write('gains.csv',comps)
    if len(groups)!=len(out): raise SystemExit('Review failed or incomplete rows')
    return out
if __name__=='__main__':
    for path in sys.argv[1:]:
        print(path,len(summarize(Path(path))),'complete groups')
