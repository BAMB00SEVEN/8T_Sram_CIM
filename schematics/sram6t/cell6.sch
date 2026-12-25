v {xschem version=3.4.4 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {6T   /   Static RAM bit-cell} 60 20 0 0 0.64 0.64 {layer=4}
T {SKY130    •    1.8 V    •    Dimensions in micrometres} 60 80 0 0 0.32 0.32 {layer=13}
T {Cross-coupled storage} 460 195 0 0 0.33 0.33 {layer=13}
T {The two diagonal wires cross without a junction.} 370 750 0 0 0.31 0.31 {layer=13}
N 360 170 600 170 {}
N 600 170 840 170 {}
N 360 670 600 670 {}
N 600 670 840 670 {}
N 600 140 600 170 {}
N 600 670 600 700 {}
N 360 170 360 220 {}
N 360 220 360 240 {}
N 360 270 240 270 {}
N 240 270 240 220 {}
N 240 220 360 220 {}
N 360 600 360 620 {}
N 360 620 360 670 {}
N 360 570 240 570 {}
N 240 570 240 620 {}
N 240 620 360 620 {}
N 360 300 360 420 {}
N 360 420 360 540 {}
N 400 270 490 270 {}
N 490 270 490 480 {}
N 490 480 490 570 {}
N 490 570 400 570 {}
N 140 380 140 420 {}
N 140 420 360 420 {}
N 140 320 140 250 {}
N 100 350 50 350 {}
N 140 350 260 350 {}
N 360 420 420 420 {}
N 420 420 420 360 {}
N 420 360 550 360 {}
N 550 360 650 480 {}
N 650 480 710 480 {}
N 840 170 840 220 {}
N 840 220 840 240 {}
N 840 270 960 270 {}
N 960 270 960 220 {}
N 960 220 840 220 {}
N 840 600 840 620 {}
N 840 620 840 670 {}
N 840 570 960 570 {}
N 960 570 960 620 {}
N 960 620 840 620 {}
N 840 300 840 420 {}
N 840 420 840 540 {}
N 800 270 710 270 {}
N 710 270 710 480 {}
N 710 480 710 570 {}
N 710 570 800 570 {}
N 1060 380 1060 420 {}
N 1060 420 840 420 {}
N 1060 320 1060 250 {}
N 1100 350 1150 350 {}
N 1060 350 940 350 {}
N 840 420 780 420 {}
N 780 420 780 360 {}
N 780 360 650 360 {}
N 650 360 550 480 {}
N 550 480 490 480 {}
C {devices/iopin.sym} 600 140 0 0 {name=p0 lab=VP}
C {devices/iopin.sym} 600 700 0 0 {name=p1 lab=VN}
C {sky130_fd_pr/pfet_01v8.sym} 380 270 0 1 {name=MPL W=0.42 L=0.15 nf=1 mult=1 model=pfet_01v8 spiceprefix=X
ad=0.1218 as=0.1218 pd=1.4200 ps=1.4200
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_01v8.sym} 380 570 0 1 {name=MNL W=1.26 L=0.15 nf=1 mult=1 model=nfet_01v8 spiceprefix=X
ad=0.3654 as=0.3654 pd=3.1000 ps=3.1000
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_01v8.sym} 120 350 0 0 {name=MAL W=0.65 L=0.15 nf=1 mult=1 model=nfet_01v8 spiceprefix=X
ad=0.1885 as=0.1885 pd=1.8800 ps=1.8800
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {devices/iopin.sym} 140 250 0 1 {name=p5 lab=BL}
C {devices/ipin.sym} 50 350 0 0 {name=p6 lab=WL}
C {devices/lab_pin.sym} 260 350 0 1 {name=p7 lab=VN}
C {devices/opin.sym} 420 420 0 0 {name=p8 lab=Q}
C {sky130_fd_pr/pfet_01v8.sym} 820 270 0 0 {name=MPR W=0.42 L=0.15 nf=1 mult=1 model=pfet_01v8 spiceprefix=X
ad=0.1218 as=0.1218 pd=1.4200 ps=1.4200
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_01v8.sym} 820 570 0 0 {name=MNR W=1.26 L=0.15 nf=1 mult=1 model=nfet_01v8 spiceprefix=X
ad=0.3654 as=0.3654 pd=3.1000 ps=3.1000
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {sky130_fd_pr/nfet_01v8.sym} 1080 350 0 1 {name=MAR W=0.65 L=0.15 nf=1 mult=1 model=nfet_01v8 spiceprefix=X
ad=0.1885 as=0.1885 pd=1.8800 ps=1.8800
nrd=0 nrs=0 sa=0 sb=0 sd=0}
C {devices/iopin.sym} 1060 250 0 0 {name=p12 lab=BLB}
C {devices/lab_pin.sym} 1150 350 0 1 {name=p13 lab=WL}
C {devices/lab_pin.sym} 940 350 0 0 {name=p14 lab=VN}
C {devices/opin.sym} 780 420 0 1 {name=p15 lab=QB}
