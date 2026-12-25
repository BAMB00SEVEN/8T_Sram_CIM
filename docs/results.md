# Where does the 8T candidate help?

The tables compare 8T_PL with the original 6T at 20 fF per line. Each percentage is 100 × (candidate / baseline − 1). A negative standby value means less power. A positive write time means a slower write. The [gain CSV](../evidence/base/gains.csv) instead assigns a positive sign to improvements.

| Point | Process | VDD (V) | °C | 6T standby (pW) | 8T_PL standby (pW) | Standby Δ | Read SNM Δ | Write time Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| nom | TT | 1.8 | 27 | 26.62 | 8.878 | -66.65% | +80.40% | +15.38% |
| hot | TT | 1.8 | 85 | 885.4 | 220.8 | -75.06% | +84.61% | +15.13% |
| low | TT | 1.62 | 27 | 19.05 | 4.088 | -78.55% | +81.38% | +17.62% |
| slow | SS | 1.62 | 85 | 5.826 | 6.57 | +12.76% | +69.21% | +19.09% |
| fast | FF | 1.8 | 0 | 538.1 | 78.95 | -85.33% | +92.44% | +12.76% |
| ffhot | FF | 1.8 | 85 | 2.122e+04 | 5331 | -74.87% | +101.14% | +12.86% |
| sf | SF | 1.8 | 27 | 22.47 | 24.55 | +9.25% | +110.41% | +14.05% |
| fs | FS | 1.8 | 27 | 7894 | 1167 | -85.21% | +55.89% | +14.31% |

The candidate improves read SNM at every selected point. It writes more slowly at all eight. Standby power drops at six points. At the two exceptions, inspect P0 and P1 independently before attributing a cause to either device stack.

## Separate the effects

1. Compare **8T with 6T** to isolate the extra read path. With matched core sizes the nominal standby power rises slightly.
2. Compare **6T_P with 6T** to isolate the longer pull-ups. Compare **8T_PL with 6T_P** to see the residual cost of adding the longer isolated port.
3. Inspect [the nine-size screen](../evidence/screen/metrics.csv). Compare 8T_P against 8T_L under the same bias and stored bit. These rows measure leakage only.
4. Check the alternative [10 fF](../evidence/load10/summary.csv) and [40 fF](../evidence/load40/summary.csv) loads and the [finer numerical run](../evidence/fine/summary.csv) before interpreting small differences.

![Wordline commands, storage nodes and bitlines during both writes and reads](../evidence/base/figures/cycle.png)

## Reproduce one decision

Filter [the per-case data](../evidence/base/metrics.csv) to point `nom`, cell `8T_PL` and test `cim_and`. Read `bits` as a two-character string. Only 11 should produce a high output. For 01 the complement-coded storage nodes are 10, so one read stack conducts and the buffered bitline goes low. Inspect `Vout_V` at 4.8 ns. Average `E_fJ` over all four input pairs and compare with `near_and` for the same cell. A missing delay for an output that stays at its initial level is expected.

Reported energy includes local sensing, gate and precharge costs within the [specified window](protocol.md). The baseline uses full-swing sensing. Differential small-swing sensing, data movement and realistic array loading could change the ranking. Eight selected operating points provide no statistical yield estimate.
