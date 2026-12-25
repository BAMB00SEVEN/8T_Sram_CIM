# Xschem capture checklist

Use the SKY130A PDK configuration. Start with the [working 6T lab](sram6t/README.md), including its [schematic](sram6t/cell6.sch) and [bench](sram6t/tb6.sch). The 8T capture and symbol remain open. In the 6T lab VN connects to ground at the top level. The reference is circuits/cells.spice. Use four-terminal 1.8 V devices, one finger, body of PMOS at VP and NMOS at 0. Use separate names for the storage nodes when instantiating two cells. Export raw netlists, compare connectivity and W/L against the reference, then repeat a write/read and SNM sweep before labelling the capture verified. Check W and L units against the installed model wrapper. Avoid a second scale factor.

| Device | D | G | S | B |
|---|---|---|---|---|
| PU left | Q | QB | VP | VP |
| PD left | Q | QB | 0 | 0 |
| Access left | BL | WL | Q | 0 |
| PU right | QB | Q | VP | VP |
| PD right | QB | Q | 0 | 0 |
| Access right | BLB | WL | QB | 0 |
| 8T select | RBL | RWL | MID | 0 |
| 8T data | MID | Q | 0 | 0 |

Both last rows are absent in 6T. For 8T, WL is the write wordline. Export the 8T_PL candidate with both PU lengths and both port lengths set to 0.18 µm. Parameter values for all devices are in docs/protocol.md. Store a PDF export and netlist hash for each checked capture.
