"""Batch run. Requires Python >=3.9, numpy, ngspice."""
import argparse, subprocess, itertools, json, hashlib, csv, sys, os, platform
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import bench as B

def butterfly(x,left,right):
    # u=x-y, z=x+y. Opposite corners are separated along z.
    a=x-left
    b=(right-x)[::-1]
    if min(np.diff(a).min(),np.diff(b).min())<=0: raise ValueError('nonmonotone sweep')
    u=np.unique(np.r_[a,b,0.])
    u=u[(u>=max(a[0],b[0])) & (u<=min(a[-1],b[-1]))]
    gap=(np.interp(u,a,x+left)-np.interp(u,b,(x+right)[::-1]))/2
    # Sign depends on which transfer curve is named first.
    return max(0.,max(gap[u<0])),max(0.,max(-gap[u>0]))

def wrdata(p):
    with p.open() as source:
        cols=source.readline().split()
    data=np.loadtxt(p,skiprows=1,ndmin=2)
    if not np.isfinite(data).all() or len(cols)!=data.shape[1]: raise ValueError('invalid data')
    return {c.lower().replace('v(','').rstrip(')'):x for c,x in zip(cols,data.T)}

def measure(w,k,test,bits,v):
    rail=lambda x,d: (x>=.9*v if d else x<=.1*v)
    if test=='leak':
        d=int(bits)
        i=-w['i(vdd'][0]*1e12
        return dict(I_pA=i,P_pW=i*v,passed=bool(rail(w['q'][0],d) and rail(w['b'][0],1-d) and i>0))
    if test in ('hold','read'):
        l,r=butterfly(w['x'],w['left'],w['right'])
        return dict(lobe1_mV=l*1000,lobe2_mV=r*1000,SNM_mV=min(l,r)*1000,
                    passed=bool(min(l,r)>0 and abs(w['x'][-1]-v)<1e-6))
    t=w['time']*1e9
    if t[-1] < (19.999 if test=='cycle' else 8.999): raise ValueError('short trace')
    def win(a,b): return (t>=a)&(t<=b)
    def val(s,x): return np.interp(x,t,w[s])
    def energy(a,b):
        grid=np.r_[a,t[(t>a)&(t<b)],b]
        p=-v*np.interp(grid,t,w['i(vdd'])
        return np.sum((p[1:]+p[:-1])*.5*np.diff(grid))*1e6
    def edge(y,a,b,th):
        idx=np.flatnonzero((y[1:]>=th)&(y[:-1]<th)&win(a,b)[1:])
        if not idx.size: raise ValueError(f'missing rising crossing {th} in {a}..{b}')
        j=idx[0]
        return t[j]+(th-y[j])*(t[j+1]-t[j])/(y[j+1]-y[j])
    if test=='cycle':
        ok=rail(val('q',.5),0) and rail(val('b',.5),1)
        row={}
        for start,d in [(0,1),(10,0)]:
            r=start+6
            for x in [4.8,5.4,8.9,9.9]:
                ok=ok and rail(val('q',start+x),d) and rail(val('b',start+x),1-d)
            lo='b' if d else 'q'
            hi='q' if d else 'b'
            ok=ok and min((w[hi]-w[lo])[win(r,r+2.1)])>0
            line=('bb' if d else 'bl') if k.startswith('6T') else 'rb'
            other=('bl' if d else 'bb')
            ok=ok and rail(val(line,r-.1),1) and rail(val(line,r+1.8),int(not k.startswith('6T') and d==0))
            if k.startswith('6T'): ok=ok and rail(val(other,r+1.8),1)
            row[f'write{d}_ps']=1000*(edge(w['q'] if d else v-w['q'],start+1.5,start+3,v/2)
                -edge(w['wr'],start+1.5,start+2,v/2))
            row[f'disturb{d}_mV']=1000*(max(w[lo][win(r,r+2.1)])-val(lo,r-.1))
            if k.startswith('6T') or d:
                row[f'drop{d}_ps']=1000*(edge(v-w[line],r,r+2,.1)-edge(w['rd'],r,r+.5,v/2))
            row[f'Ewrite{d}_fJ']=energy(start+.5,start+5.4)
            row[f'Eread{d}_fJ']=energy(start+5.4,start+9.9)
        return dict(**row,passed=bool(ok))
    a,b=map(int,bits)
    y=a&b if test.endswith('and') else a|b
    ok=True
    for i,bit in enumerate([a,b]):
        d=1-bit if test=='cim_and' else bit
        q,bar=w[f'q{i}'],w[f'b{i}']
        ok=ok and min((q-bar)*(2*d-1))>0 and rail(q[0],d) and rail(bar[0],1-d) and rail(q[-1],d) and rail(bar[-1],1-d)
        if test.startswith('near'): ok=ok and rail(val(f'd{i}',4.8),bit)
    out=w['out']
    switch=y!=int(test=='cim_and')
    valid=rail(out,y)
    sample=val('out',4.8)
    ok=ok and all(valid[win(4.5,4.9)]) and rail(out[0],int(test=='cim_and'))
    for key in w:
        if key.startswith(('rb','bb','bl')):
            ok=ok and rail(val(key,1.9),1) and rail(w[key][-1],1)
    if test.startswith('cim'): ok=ok and rail(val('rb',4.8),int(not switch))
    row=dict(expected=y,Vout_V=sample,E_fJ=energy(.5,8.5),passed=bool(ok))
    if switch:
        row['delay_ps']=1000*(edge(out if y else v-out,2,4.9,v/2)-edge(v-w['req'],2,2.5,v/2))
    return row

def jobs(args):
    for pt,k in itertools.product(args.points,args.cells):
        for bit in '01': yield pt,k,'leak',bit,B.leak(k,int(bit))
        if args.leak_only: continue
        for r in [0,1]: yield pt,k,('hold','read')[r],'',B.snm(k,r,B.POINTS[pt][1],args.steps)
        yield pt,k,'cycle','',B.cycle(k,args.load,args.dt)
        for mode in ['near_and','near_or']+([] if k.startswith('6T') else ['cim_and','cim_or']):
            for a,b in itertools.product([0,1],repeat=2):
                yield pt,k,mode,f'{a}{b}',B.compute(k,mode,a,b,args.load,args.dt)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--points',nargs='+',choices=B.POINTS,default=['nom'])
    p.add_argument('--cells',nargs='+',choices=B.SIZES,default=['6T','8T'])
    p.add_argument('--load',type=float,default=20)
    p.add_argument('--steps',type=int,default=1800)
    p.add_argument('--dt',type=float,default=5)
    p.add_argument('--gmin',type=float,default=1e-16)
    p.add_argument('--leak-only',action='store_true')
    p.add_argument('--workers',type=int,default=2)
    p.add_argument('--out',default='runs/nominal')
    args=p.parse_args()
    out=Path(args.out)
    decks=list(jobs(args))
    for pt in args.points: B.models(B.POINTS[pt][0])
    version=subprocess.check_output(['ngspice','-v'],text=True)
    out.mkdir(parents=True,exist_ok=False)
    files=list((B.ROOT/'circuits').glob('*.spice'))+list((B.ROOT/'scripts').glob('*.py'))
    for pt in args.points:
        for line in B.models(B.POINTS[pt][0]).splitlines():
            if line.startswith(('.include','.lib')):
                f=Path(line.split('"')[1])
                files.append(f)
                if 'corner.spice' in f.name and 'mismatch' not in f.name:
                    files.append(f.with_name(f.name.replace('corner.spice','pm3.spice')))
    sha={str(f.relative_to(B.ROOT) if f.is_relative_to(B.ROOT) else f):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    (out/'manifest.json').write_text(json.dumps(dict(args=vars(args),ngspice=version,
        python=platform.python_version(),numpy=np.__version__,sha256=sha,points=B.POINTS,sizes=B.SIZES),indent=2))
    def run(job):
        pt,k,t,b,net=job
        d=out/pt/k/(t+b)
        d.mkdir(parents=True)
        c,v,temp=B.POINTS[pt]
        row=dict(point=pt,corner=c,VDD=v,temp_C=temp,load_fF=args.load,cell=k,test=t,bits=b)
        deck=B.header(k,pt,args.gmin)+net
        if t=='leak': deck=deck.replace('abstol=1e-15','abstol=1e-19')
        (d/'tb.cir').write_text(deck)
        try:
            r=subprocess.run(['ngspice','-b','tb.cir'],cwd=d,stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT,text=True,timeout=120)
            (d/'ngspice.log').write_text(r.stdout)
            if r.returncode or any(x in r.stdout.lower() for x in ['aborted','error:','timestep too small']):
                raise ValueError('see ngspice.log')
            row.update(measure(wrdata(d/'wave.dat'),k,t,b,v))
        except Exception as e: row.update(passed=False,error=str(e))
        if not row['passed']: print('FAIL',d,row.get('error','check voltages'),flush=True)
        return row
    with ThreadPoolExecutor(args.workers) as pool: rows=list(pool.map(run,decks))
    with (out/'metrics.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        writer.writeheader()
        writer.writerows(rows)
    passed=sum(r['passed'] for r in rows)
    print(f'{passed}/{len(rows)} passed in {out}')
    if passed!=len(rows): sys.exit(1)
if __name__=='__main__': main()
