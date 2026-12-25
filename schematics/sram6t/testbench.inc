* For a manual top-level drawing ONLY. Add your TT model separately.
.temp 27

.options method=gear reltol=1e-5 abstol=1e-15
+ vntol=1e-7 gmin=1e-16
VDD VP 0 1.8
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
Bwl WL 0 v=v(wr)+v(rd)
Bpc pcb 0 v=v(pc)+v(pr)
Xpbl BL pcb VP VP sky130_fd_pr__pfet_01v8
+ W=2 L=0.15 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58
Xpbb BLB pcb VP VP sky130_fd_pr__pfet_01v8
+ W=2 L=0.15 nf=1 ad=0.58 as=0.58 pd=4.58 ps=4.58
Cbl BL 0 20f
Cbb BLB 0 20f
.nodeset v(Q)=0 v(QB)=1.8
.control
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
.endc
