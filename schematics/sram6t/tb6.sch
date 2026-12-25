v {xschem version=3.4.4 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {6T   /   Write, hold and read} 50 10 0 0 0.62 0.62 {layer=4}
T {01    CELL UNDER TEST} 50 110 0 0 0.35 0.35 {layer=13}
T {02    MODEL LIBRARY} 50 700 0 0 0.35 0.35 {layer=13}
T {03    CONTROL AND BITLINE DRIVERS} 640 110 0 0 0.35 0.35 {layer=13}
T {04    TRANSIENT AND MEASUREMENTS} 1280 110 0 0 0.35 0.35 {layer=13}
N 410 280 440 280 {}
N 410 400 440 400 {}
N 130 280 100 280 {}
N 130 400 100 400 {}
N 130 340 100 340 {}
N 270 180 240 180 {}
N 270 500 240 500 {}
C {cell6.sym} 270 340 0 0 {name=Xmem}
C {devices/opin.sym} 440 280 0 0 {name=p1 lab=Q}
C {devices/opin.sym} 440 400 0 0 {name=p2 lab=QB}
C {devices/lab_pin.sym} 100 280 0 0 {name=p3 lab=BL}
C {devices/lab_pin.sym} 100 400 0 0 {name=p4 lab=BLB}
C {devices/lab_pin.sym} 100 340 0 0 {name=p5 lab=WL}
C {devices/lab_pin.sym} 240 180 0 0 {name=p6 lab=VP}
C {devices/lab_pin.sym} 240 500 0 0 {name=p7 lab=0}
C {devices/vsource.sym} 80 620 0 0 {name=VDD value=1.8 savecurrent=false}
C {devices/lab_pin.sym} 80 590 0 0 {name=p9 lab=VP}
C {devices/lab_pin.sym} 80 650 0 0 {name=p10 lab=0}
C {devices/capa.sym} 200 620 0 0 {name=Cbl value=20f m=1}
C {devices/lab_pin.sym} 200 590 0 0 {name=p12 lab=BL}
C {devices/lab_pin.sym} 200 650 0 0 {name=p13 lab=0}
C {devices/capa.sym} 320 620 0 0 {name=Cbb value=20f m=1}
C {devices/lab_pin.sym} 320 590 0 0 {name=p15 lab=BLB}
C {devices/lab_pin.sym} 320 650 0 0 {name=p16 lab=0}
C {devices/bsource.sym} 450 620 0 0 {name=Bwl VAR=V FUNC="v(wr)+v(rd)"}
C {devices/lab_pin.sym} 450 590 0 0 {name=p18 lab=WL}
C {devices/lab_pin.sym} 450 650 0 0 {name=p19 lab=0}
C {devices/code_shown.sym} 50 750 0 0 {name=MODEL only_toplevel=true value="tcleval(.lib $::env(SKY_LIB) tt)"}
C {devices/code_shown.sym} 640 190 0 0 {name=STIM only_toplevel=true value=".temp 27

.options method=gear reltol=1e-5 abstol=1e-15
+ vntol=1e-7 gmin=1e-16
.model drive sw(ron=25 roff=1e16 vt=0.9 vh=0.01)
Vw1 en1 0 pulse(0 1.8 1n 50p 50p 2.9n 40n)
Vw0 en0 0 pulse(0 1.8 11n 50p 50p 2.9n 40n)
S1 BL VP en1 0 drive
S2 BLB 0 en1 0 drive
S3 BL 0 en0 0 drive
S4 BLB VP en0 0 drive
Vwr wr 0 pulse(0 1.8 1.5n 50p 50p 1.9n 10n)
Vrd rd 0 pulse(0 1.8 6n 50p 50p 1.9n 10n)
Vpr pc 0 pulse(0 1.8 0.7n 50p 50p 3.5n 10n)
Vpr2 pr 0 pulse(0 1.8 5.5n 50p 50p 2.8n 10n)
Bpc pcb 0 v=v(pc)+v(pr)
Xpbl BL pcb VP VP sky130_fd_pr__pfet_01v8
+ W=2 L=0.15 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58
Xpbb BLB pcb VP VP sky130_fd_pr__pfet_01v8
+ W=2 L=0.15 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58
.nodeset v(Q)=0 v(QB)=1.8"}
C {devices/code_shown.sym} 1280 190 0 0 {name=RUN only_toplevel=true value=".control
set num_threads=1
set wr_singlescale
set wr_vecnames
set numdgt=12
tran 5p 20n 0 5p
write cell6.raw v(wl) v(q) v(qb) v(bl) v(blb) v(pcb) v(wr) v(rd) i(vdd)
wrdata wave.dat v(wl) v(q) v(qb) v(bl) v(blb) v(pcb) v(wr) v(rd) i(vdd)
meas tran tw1 trig v(wl) val=0.9 rise=1 targ v(q) val=0.9 rise=1
meas tran tw0 trig v(wl) val=0.9 rise=3 targ v(q) val=0.9 fall=1
meas tran disturb1 max v(qb) from=6n to=8.1n
meas tran disturb0 max v(q) from=16n to=18.1n
.endc"}
