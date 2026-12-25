"""Generate inspectable ngspice decks. Dimensions in um."""
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
LIB='\n'.join((ROOT/'circuits'/f).read_text() for f in ['cells.spice','logic.spice'])
SIZES={'6T':(1,.15),'8T':(1,.15),'8T_W':(.42,.15),'8T_L':(1,.18),
       '8T_WL':(.42,.18),'8T_L25':(1,.25),'8T_P':(1,.15),'8T_PL':(1,.18),'6T_P':(1,.15)}
POINTS={'nom':('tt',1.8,27),'hot':('tt',1.8,85),'low':('tt',1.62,27),
        'slow':('ss',1.62,85),'fast':('ff',1.8,0),'ffhot':('ff',1.8,85),
        'sf':('sf',1.8,27),'fs':('fs',1.8,27)}

def models(c):
    if os.getenv('SKY_RAW'):
        root=Path(os.environ['SKY_RAW']).resolve()
        paths=[root/f'cells/{d}/sky130_fd_pr__{d}__{p}.corner.spice'
               for d in ('nfet_01v8','pfet_01v8') for p in (c,'mismatch')]
        paths.append(root/'models/parameters/lod.spice')
        for p in paths:
            if not p.is_file(): raise FileNotFoundError(p)
        return ''.join(f'.include "{p}"\n' for p in paths)+(
            '.option scale=1u\n.param sky130_fd_pr__nfet_01v8__dlc_rotweak=0 '
            'sky130_fd_pr__pfet_01v8__dlc_rotweak=0\n')
    p=Path(os.getenv('SKY_LIB',str(Path(os.getenv('PDK_ROOT','/foss/pdks'))/
                'sky130A/libs.tech/ngspice/sky130.lib.spice'))).resolve()
    if not p.is_file(): raise FileNotFoundError(f'{p} missing. Set SKY_LIB to sky130.lib.spice')
    return f'.lib "{p}" {c}\n'

def header(k,point,gmin):
    c,v,t=POINTS[point]
    w,l=SIZES[k]
    return f"""* {k} / {point} / schematic
{models(c)}
.temp {t}
.param vs={v} rw={w} rl={l} pl={.18 if k in ('8T_P','8T_PL','6T_P') else .15}
.options method=gear reltol=1e-5 abstol=1e-15 vntol=1e-7 gmin={gmin}
{LIB}
VDD vp 0 {v}
"""

def finish(analysis,nodes,extra=''):
    vectors=' '.join('v('+x+')' for x in nodes.split())
    return f""".control
set wr_singlescale
set wr_vecnames
set numdgt=12
set num_threads=1
{analysis}
wrdata wave.dat {vectors} {extra}
quit
.endc
.end
"""

def cell(k,s,bl,bb,wl,rb,rl):
    base=f'Xmem{s} q{s} b{s} {bl} {bb} {wl} vp '
    return base+('cell6' if k.startswith('6T') else f'{rb} {rl} cell8')+'\n'

def leak(k,bit):
    return (cell(k,'','vp','vp','0','vp','0')+
            f".nodeset v(q)={{{bit}*vs}} v(b)={{{1-bit}*vs}}\n"+
            finish('op','q b','i(vdd)'))

def snm(k,read,v,steps):
    wl='vp' if read and k.startswith('6T') else '0'
    net=f"""Vin x 0 0
Xl left x vp {wl} vp halfcell
Xr right x vp {wl} vp halfcell
"""
    if k!='6T': net+=f"Xrd vp {'vp' if read else '0'} left readport\n"
    return net+finish(f'dc Vin 0 {v} {v/steps:.14g}','x left right')

def pre(name,load,pc='pc'):
    return f'Xp{name} {name} {pc} vp vp pch width=2\nC{name} {name} 0 {load}f\n'

def cycle(k,load,dt):
    is6=k.startswith('6T')
    net=""".model drive sw(ron=25 roff=1e16 vt=0.9 vh=0.01)
Vw1 en1 0 pulse(0 {vs} 1n 50p 50p 2.9n 40n)
Vw0 en0 0 pulse(0 {vs} 11n 50p 50p 2.9n 40n)
S1 bl vp en1 0 drive
S2 bb 0 en1 0 drive
S3 bl 0 en0 0 drive
S4 bb vp en0 0 drive
Vwr wr 0 pulse(0 {vs} 1.5n 50p 50p 1.9n 10n)
Vrd rd 0 pulse(0 {vs} 6n 50p 50p 1.9n 10n)
Vpr pc 0 pulse(0 {vs} 0.7n 50p 50p 3.5n 10n)
Vpr2 pr 0 pulse(0 {vs} 5.5n 50p 50p 2.8n 10n)
.nodeset v(q)=0 v(b)={vs}
"""
    if is6: net+='Bwl wl 0 v=v(wr)+v(rd)\nBpc p6 0 v=v(pc)+v(pr)\n'
    else: net+=pre('rb',load,'pr')
    for line in ['bl','bb']: net+=pre(line,load,'p6' if is6 else 'pc')
    net+=cell(k,'','bl','bb','wl' if is6 else 'wr','rb','rd')
    return net+finish(f'tran {dt}p 20n 0 {dt}p','wr rd q b bl bb'+('' if is6 else ' rb'),'i(vdd)')

def compute(k,mode,a,b,load,dt):
    is6=k.startswith('6T')
    shared=mode.startswith('cim')
    if is6 and shared: raise ValueError('No shared 6T reads')
    comp=mode=='cim_and'
    net="""Vreq req 0 pulse({vs} 0 2n 50p 50p 2.9n 20n)
Vpre preb 0 pulse({vs} 0 1n 50p 50p 4.4n 20n)
Xpre preb pc vp inv
Xwl req sel vp inv
Cout out 0 5f
"""
    lines=[]
    for i,bit in enumerate([a,b]):
        d=1-bit if comp else bit
        net+=f'.ic v(q{i})={{{d}*vs}} v(b{i})={{{1-d}*vs}}\n'
        r='rb' if shared else f'rb{i}'
        if is6:
            net+=cell(k,i,f'bl{i}',f'bb{i}','sel','vp','0')
            net+=pre(f'bl{i}',load)+pre(f'bb{i}',load)
            r=f'bb{i}'
        else:
            net+=cell(k,i,'vp','vp','0',r,'sel')
            if not shared or i==0: net+=pre(r,load)
        if r not in lines: lines.append(r)
        if not shared: net+=f'Xs{i} {r} d{i} vp inv\n'
    if shared:
        net+=('Xs rb bar vp inv\nXout bar out vp inv\n' if comp else 'Xs rb out vp inv\n')
    else: net+=f"Xgate d0 d1 out vp {mode.split('_')[1]}2\n"
    return net+finish(f'tran {dt}p 9n 0 {dt}p',
            'req pc sel q0 b0 q1 b1 out '+' '.join(lines)+('' if shared else ' d0 d1'),'i(vdd)')

