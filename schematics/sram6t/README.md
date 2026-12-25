# 6T SRAM lab with Xschem and SKY130A

This is the baseline with 0.15 µm channel lengths. Keep the optimized variant separate. The cell uses two CMOS inverters and two NMOS pass devices. All sources and precharge loads belong to the testbench.

## Run the existing design first

Mount the repository under /foss/designs as described in the [project quick start](../../README.md). Inside the IIC-OSIC-TOOLS graphical container, in a terminal, run

```bash
sak-pdk sky130A
cd /foss/designs/sky130-sram-cim/schematics/sram6t
export SKY_LIB="$PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice"
export XS_RC="$PDK_ROOT/sky130A/libs.tech/xschem/xschemrc"
ls -l "$SKY_LIB" "$XS_RC"
bash run.sh
xschem --rcfile "$XS_RC" --tcl 'append XSCHEM_LIBRARY_PATH :[pwd]' tb6.sch &
```

If the command sak-pdk is unavailable, use the two explicit file paths after locating the installed sky130A folder. If you have already selected sky130A the same commands work without changing PDK. Use a graphical launcher such as start_x.sh for the GUI. Batch simulation also works in shell mode. Keep model paths free of spaces.

The script creates a unique run directory and invokes Xschem's SPICE netlister, ngspice and Python. Inspect the printed path. It contains the actual tb6.spice deck, ngspice.log, cell6.raw, wave.dat and check.txt. Matplotlib, if present, produces waveforms.png. To view a raw result enter ngspice, then type these commands with the actual path.

```
load /foss/designs/sky130-sram-cim/schematics/sram6t/run-XXXXXX/cell6.raw
plot v(wl) v(pcb)
plot v(q) v(qb)
plot v(bl) v(blb)
quit
```

## Draw your own copy

1. In the terminal, from the supplied sram6t folder create a sibling practice folder. The reference drawing stays intact.

```bash
mkdir -p ../my6t
cp cell6.sym tb6.sch run.sh verify.py plot.py ../my6t/
cd ../my6t
xschem --rcfile "$XS_RC" --tcl 'append XSCHEM_LIBRARY_PATH :[pwd]' &
```

2. Create a blank schematic and save as cell6.sch in my6t. Use Insert to select sky130_fd_pr/pfet_01v8.sym twice and sky130_fd_pr/nfet_01v8.sym four times. Select a device and press q to edit. Keep the standard symbol, model name and spiceprefix=X. Enter W and L as plain numbers in micrometres. Use nf=1 and mult=1. Preserve unique device names.

3. Place MPL over MNL in the left inverter and MPR over MNR on the right. Keep MAL outside the left pair and MAR outside the right pair. Use w to draw wires and Escape to finish each net. Read the four D, G, S and B pin markers. The small B terminal is a separate electrical connection.

| Device | W | L | Drain | Gate | Source | Body |
|---|---:|---:|---|---|---|---|
| MPL | 0.42 | 0.15 | Q | QB | VP | VP |
| MNL | 1.26 | 0.15 | Q | QB | VN | VN |
| MPR | 0.42 | 0.15 | QB | Q | VP | VP |
| MNR | 1.26 | 0.15 | QB | Q | VN | VN |
| MAL | 0.65 | 0.15 | BL | WL | Q | VN |
| MAR | 0.65 | 0.15 | BLB | WL | QB | VN |

4. Connect both drains in each inverter. Connect each output to both gates of the opposite inverter. Q and QB must stay separate. The reference has crossings with no junction. An easier approach is to label the opposite gates QB on the left and Q on the right with devices/lab_pin.sym. Connect both access gates to WL. Wire an additional net label VN wherever the NMOS body contact is hard to reach.

5. Place one devices/ipin.sym with lab=WL, four devices/iopin.sym with labels BL, BLB, VP and VN, plus two devices/opin.sym with labels Q and QB. Use q to set lab on each pin. Keep the exact seven names so that cell6.sym can bind the pins. These two observation pins carry no additional sensing load. The bench connects VP to 1.8 V and VN to SPICE node 0.

6. Match the junction parameters below to reproduce the reference. The standard symbols may prefill expressions. Set nrd=nrs=0 and sa=sb=sd=0 as individual fields. For a later width sweep recalculate the junctions. Here AD=AS=0.29W and PD=PS=2(W+0.29), a schematic approximation.

| Pair | ad and as (µm²) | pd and ps (µm) |
|---|---:|---:|
| Pull-up | 0.1218 | 1.42 |
| Pull-down | 0.3654 | 3.10 |
| Access | 0.1885 | 1.88 |

7. Save. Open tb6.sch and inspect the Xmem instance. Run bash run.sh in my6t. Verify Xmem Q QB BL BLB WL VP 0 cell6, the subcircuit declaration and the six XM lines printed by the script. Compare terminal names to the table. The testbench netlist contains two extra PMOS devices for precharging. Only the six inside cell6 belong to the bit-cell.

## Understand or rebuild the testbench

In the included tb6.sch, devices/vsource.sym drives VP, devices/capa.sym provides 20f on BL and BLB, and devices/bsource.sym implements Bwl with VAR=V and FUNC=v(wr)+v(rd). The three devices/code_shown.sym instances contain the TT model section, control signals with precharge and write drivers, and measurement commands. Select and press q to inspect each. Values such as en0, en1 and pcb are internal to these commands.

For an alternative manual top-level, instantiate cell6.sym once. Label its connections Q, QB, BL, BLB, WL, VP and 0 for VN. Insert a code_shown.sym with value set to tcleval(.lib $::env(SKY_LIB) tt) and another with the full text of testbench.inc pasted into its value. That alternate block already supplies the capacitors, wordline and VDD. Do not also add it to tb6.sch. Text-only sources can trigger Xschem open-net diagnostics, so use the supplied graphical bench as the main path.

The write drivers use complementary 25 ohm switches. The precharge PMOS devices are each 2/0.15 µm. PCB low enables precharge. WR and RD are disjoint commands summed into the single cell wordline. The initial .nodeset only helps the DC solver find Q low. No storage node has an ideal voltage driver.

| Event | Times in ns |
|---|---|
| Disable precharge for writing | 0.7 and 10.7 |
| Drive BL high, BLB low, then the opposite on the second write | 1 to about 4 and 11 to about 14 |
| Assert WL for writing | 1.5 to 3.45 and 11.5 to 13.45 |
| Recharge both bitlines | from about 4.3 and 14.3 |
| Release precharge before reads | 5.5 and 15.5 |
| Assert WL for reads | 6 to 7.95 and 16 to 17.95 |
| Recharge after each read | from about 8.4 and 18.4 |

Check the output table in reference/check.txt. A logic high must be at least 1.62 V and low at most 0.18 V at the sampling points. Verify the low node rises briefly without flipping. Free bitlines can show overshoot from capacitive coupling. The rail test is functional and does not prove reliability, SNM or leakage. A read of 1 discharges BLB, and a read of 0 discharges BL. A constantly driven bitline can invalidate the read.

## Reference and debugging

The supplied reference traces were generated by netlisting these Xschem files with Xschem 3.4.4 and SKY130 symbols, then running ngspice 44.2 against the same public TT device models as the parent capstone study. The public primitive revision was f62031a1be9aefe902d6d54cddd6f59b57627436. The local model library path in the archived deck belongs to the verification environment. Regenerate the deck with bash run.sh on your installation. A different PDK revision may change exact timing.

- If a symbol is missing, run from the folder containing all three Xschem files, verify XS_RC and select the installed sky130A device library.
- If a model cannot be found, inspect the .lib line. It must resolve to an existing model file and section tt. MOS instances should have an X prefix and sky130_fd_pr__ device names.
- A stuck midpoint suggests shorted feedback or missing cross-coupling. Compare each XM line with the table. Do not permanently clamp Q or QB.
- If the 20 ns trace ends early, inspect ngspice.log and check the switches and supplies before changing tolerances.
- If measurements differ, compare the PDK, pin order, junction estimates, body ties, drive resistance, 50 ps command edges and 20 fF loads before resizing.
- Write time is the delay from the WL 0.9 V crossing to Q crossing 0.9 V in the correct direction. The third rising edge is the second write. The reported disturb values are peak low-node voltages during each read.
