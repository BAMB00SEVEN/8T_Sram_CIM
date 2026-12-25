# Physical work, pending

Start with the matched storage core in Magic or KLayout. Share diffusion only where legal. Use horizontal supply and wordline tracks, vertical BL/BLB and RBL, symmetric storage nodes, taps and explicit pin labels. Keep the 8T read stack on the column edge. Attempt a two-by-two abutment check before quoting pitch.

1. Record the active sky130A tech file, tool versions, variant and local pin names. Save the editable layout and GDS.
2. Run the installed PDK DRC deck. Record the check style, full log, errors by rule and screenshots. A partial basic check cannot establish sign-off.
3. Extract a connectivity netlist for Netgen. Compare against a flattened device-level schematic netlist, with matching port and bulk names, using the PDK setup file. Review device counts, width, length and pin correspondence and save the complete log.
4. Independently extract parasitics. Save settings and rerun the same nominal and limiting cases with the extracted cell. Tabulate pre/post change.
5. Report actual tiled pitch X × Y in µm² per bit with a consistent boundary, and isolated bounding box separately. Compute area overhead = 100 (A8/A6 − 1). Until measured, leave area blank. Two extra devices do not establish a 33% layout overhead.

If unfinished, retain open violations and state exactly which checks ran. No GDS, DRC, LVS or extraction is claimed in this release.
