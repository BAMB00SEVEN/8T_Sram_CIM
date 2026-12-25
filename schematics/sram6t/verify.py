"""Check a 1.8 V cycle from the accompanying Xschem testbench. No third-party packages."""
import sys, math
from pathlib import Path
with Path(sys.argv[1]).open() as f:
    cols=f.readline().lower().split()
    rows=[dict(zip(cols,map(float,line.split()))) for line in f if line.strip()]
def check(cond,reason):
    if not cond: raise SystemExit("FAIL  "+reason)
check(rows and rows[-1]['time'] >= 19.999e-9, "simulation stopped early")
check(all(math.isfinite(x) for row in rows for x in row.values()),'invalid data')
def high(x): return x >= 1.62
def low(x): return x <= .18
def rail(x,d): return high(x) if d else low(x)
def at(ns):
    return min(rows,key=lambda r:abs(r['time']-ns*1e-9))
def value(row,key): return row['v('+key+')']
print('Time/ns   WL       Q       QB      BL      BLB     phase')
for t,q,wl,bl,bb,phase in [(.5,0,0,1,1,'initial'),(3,1,1,1,0,'write 1'),
 (4.9,1,0,1,1,'hold 1'),(7.8,1,1,1,0,'read 1'),(9.8,1,0,1,1,'restore 1'),
 (13,0,1,0,1,'write 0'),(14.9,0,0,1,1,'hold 0'),(17.8,0,1,0,1,'read 0'),(19.8,0,0,1,1,'restore 0')]:
    r=at(t)
    names=['wl','q','qb','bl','blb']
    print(f'{t:5.1f}  '+''.join(f'{value(r,k):8.3f}' for k in names)+'    '+phase)
    for key,d in zip(names,[wl,q,1-q,bl,bb]):
        check(rail(value(r,key),d),f'{phase} {key} outside rail band')
for t,d in [(6,1),(16,0)]:
    for k in ['bl','blb']:check(high(value(at(t-.1),k)),k+' not precharged')
    for r in rows:
        if t<=r['time']*1e9<=t+2.1:
            check((value(r,'q')-value(r,'qb'))*(2*d-1)>0,'read upset')
            check(high(value(r,'pcb')),'precharge PMOS enabled during read')
            check(low(value(r,'wr')),'write strobe during read')
    for r in rows:
        if t-3<=r['time']*1e9<=t+3.8:
            check((value(r,'q')-value(r,'qb'))*(2*d-1)>0,'storage polarity lost')
print('PASS  Write, hold, precharge, read and restore for both values.')
