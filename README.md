# SKY130 SRAM · 6T, 8T and compute-in-memory

**Design and Analysis of a Leakage-Optimized 8T SRAM Bit-Cell with Compute-in-Memory Extension for Low-Power Edge AI Inference**

[Start in WSL2](docs/setup.md) · [6T Xschem lab](schematics/sram6t/README.md) · [Project blueprint](docs/SRAM-Blueprint.pdf) · [Experimental protocol](docs/protocol.md) · [30-paper guide](docs/SRAM-Reading-Guide.pdf)

Can a separate read port improve SRAM stability while longer devices cut standby power? This engineering capstone compares four SKY130 bit-cells and uses two selected rows to evaluate one-bit AND and OR. The results come from **pre-layout transistor simulations**. They do not measure a fabricated chip or a complete AI accelerator.

![Read butterfly curves for 6T, 8T and the tuned 8T cell. The shaded square illustrates read static noise margin.](evidence/base/figures/butterfly.png)

## What the comparison shows

At the typical process corner, 1.8 V, 27 °C and 20 fF per dynamic bitline, the tuned 8T cell tolerates a larger static read disturbance. The price is a longer write delay.

| Cell | Change from the 6T baseline | Mean standby (pW/bit) | Read SNM (mV) | Worst write (ps) | Mean read (fJ) |
|---|---|---:|---:|---:|---:|
| 6T | Cross-coupled core with two access devices | 26.620 | 381.8 | 51.38 | 73.25 |
| 8T | Add an isolated two-transistor read port | 26.854 | 693.9 | 55.92 | 38.96 |
| 6T_P | Lengthen both pull-ups to 0.18 µm | 8.863 | 375.3 | 53.49 | 73.25 |
| 8T_PL | Lengthen both pull-ups and both read devices to 0.18 µm | 8.878 | 688.8 | 59.29 | 39.13 |

Source data · [Per-case measurements](evidence/base/metrics.csv) · [Summary](evidence/base/summary.csv) · [Paired changes](evidence/base/gains.csv)

- **Read stability.** The isolated port raises read static noise margin (SNM) by 81.76% for 8T versus 6T. During a read, the stored node controls a transistor gate while the separate bitline discharges.
- **Leakage.** The tuned 8T saves 66.65% in nominal standby power versus 6T. The matched 6T_P uses slightly less power still. The longer pull-ups explain most of the reduction.
- **Corner sensitivity.** The tuned 8T uses more standby power than 6T at SS / 1.62 V / 85 °C (+12.76%) and SF / 1.8 V / 27 °C (+9.25%). Its worst nominal write takes 15.38% longer. See [all eight conditions](docs/results.md).

## Run a first check

From the repository root in a Linux shell with Python 3.10+, Make and NumPy, run the offline checks. These use the committed data and need no PDK.

```bash
make check
```

Seven tests check the measurement code, all 784 recorded cases, 68 nominal waveforms and regenerated tables. A separate check exercises the archived 6T Xschem trace. To run new experiments, follow the [WSL2 and IIC-OSIC-TOOLS setup](docs/setup.md), then run inside the container.

```bash
make doctor
make gates       # Icarus Verilog, 24 Boolean checks
make lab6        # Xschem netlist and ngspice cycle
make nominal     # 68 decks across four cell variants
JOBS=2 make study
```

Each simulation requires a fresh output folder. The [evidence guide](evidence/README.md) explains the pinned source models, preserved logs and the initial testbench failure.

## How two rows compute

A charged read bitline (RBL) discharges if either selected cell stores a one. The final voltage represents NOR before sensing. The two operations below use separate encodings.

| Operation | Values stored | Sense path | Near-memory energy | Shared RBL energy |
|---|---|---|---:|---:|
| OR | A, B | Invert RBL | 157.34 fJ | 106.48 fJ |
| AND | ¬A, ¬B | Buffer RBL | 135.55 fJ | 114.26 fJ |

These are nominal 8T_PL means over 00, 01, 10 and 11. The near-memory circuit reads independent columns and then evaluates a CMOS gate. Shared-RBL AND saves about 21.30 fJ per use before complement generation, storage and programming. Charging those costs to the operation can reverse the advantage.

![Simulated RBL waveforms for OR with true inputs and AND with complemented inputs](evidence/base/figures/rbl.png)

For a binary mask example, 1010 AND 1100 gives 1000, while OR gives 1110. Each output bit is one instance of the two-operand experiment. Workload accuracy, energy per inference and array throughput remain open questions.

## Explore the repository

| Goal | Files |
|---|---|
| Inspect transistor connections | [Storage and read port](circuits/cells.spice) · [Logic](circuits/logic.spice) · [Pin map](schematics/README.md) |
| Build and test the 6T baseline | [Schematic](schematics/sram6t/cell6.sch) · [Testbench](schematics/sram6t/tb6.sch) · [Waveforms](schematics/sram6t/reference/waveforms.png) |
| Reproduce a measurement | [Deck generator](scripts/bench.py) · [Measurement code](scripts/run.py) · [Tables](scripts/summary.py) · [Plots](scripts/plot.py) |
| Check Boolean behavior | [Gate model](rtl/gates.v) · [Exhaustive testbench](tests/gates_tb.v) · [CI workflow](.github/workflows/check.yml) |
| Prepare the report | [Reading matrix](docs/literature.md) · [RIS citations](docs/SRAM-References.ris) · [Project plan and viva prompts](docs/plan.md) |
| Continue the design | [Layout checklist](layout/README.md) · [Contributing](CONTRIBUTING.md) |

## Remaining milestones

- [x] Compare four main variants, screen nine sizes and test two alternative bitline loads.
- [x] Capture the baseline 6T schematic and verify both stored values in a transient bench.
- [x] Evaluate independent-column and shared-RBL logic with all four input pairs.
- [ ] Capture 8T and 8T_PL in Xschem and compare the exported netlists against SPICE.
- [ ] Check tiled layout, DRC, LVS and extracted parasitics.
- [ ] Evaluate local mismatch, unselected-row leakage and a workload with encoding costs.

The team has not selected a distribution license. PDK libraries are external dependencies.
