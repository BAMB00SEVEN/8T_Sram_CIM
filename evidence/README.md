# Reference run and reproduction

The plots and CSVs here come from ngspice 44.2 with SKY130 1.8 V standard-VT devices from [this pinned SkyWater primitive source](https://github.com/google/skywater-pdk-libs-sky130_fd_pr/tree/f62031a1be9aefe902d6d54cddd6f59b57627436). The calculation was run on Linux outside the IIC container. The installed open_pdks wrapper can differ. Keep reruns separate, check dimensions and model versions and report your local evidence. The PDK is external to this repository.

For the reference path, use Linux and the same tools. Point SKY_RAW at the checkout root. The script includes only the two required device corner files, their mismatch parameter definitions and LOD definitions with the 1 µm scale and zero dlc rotation adjustments used by all.spice. No random mismatch is enabled. The unprocessed full library references unrelated devices that can fail to parse in ngspice. The installed SKY_LIB route is the default when SKY_RAW is unset.

```bash
git clone https://github.com/google/skywater-pdk-libs-sky130_fd_pr.git "$HOME/sky-pr"
git -C "$HOME/sky-pr" checkout --detach f62031a1be9aefe902d6d54cddd6f59b57627436
export SKY_RAW="$HOME/sky-pr"
make doctor
JOBS=2 make study STUDY=runs/reference
unset SKY_RAW
```

The manifests record the original absolute paths, versions and hashes. Compare the hash values after accounting for the changed path. Recreate portable decks with the generator. Raw archived decks use the original model paths. Use the new deck when re-simulating elsewhere.

| Directory | Checks | Scope |
|---|---:|---|
| screen | 36 | 9 sizing variants × two stored values × nominal and hot |
| base | 544 | 8 selected conditions × 68 decks |
| fine | 68 | TT nominal, 2.5 ps timestep, 3600 sweep intervals, gmin 1e−17 S |
| load10, load40 | 136 | Two nominal load sensitivities |
| Total | 784 | All passed after testbench correction. Includes repeated DC controls. |

Each central group has two leakage operating points, hold and read DC sweeps, one transient memory cycle, eight independent read-plus-gate cases and, for each 8T, eight shared-line cases. The gates.log file is a separate Icarus Verilog 12.0 run. All CSVs and manifests are included. The compressed archive stores the final simulator logs, generated decks and nominal 20 fF traces. To inspect, run `tar -xzf evidence/nominal-and-logs.tar.gz -C runs` in a new, empty runs directory or choose a separate directory. Plot with `python3 scripts/plot.py runs/base` after unpacking. Non-nominal raw traces regenerate via make study.

**Debug history.** An exploratory run using .nodeset in compute transients failed 96 of 544 checks in fast and sf. DC convergence placed both nodes near the inverter trip voltage before selection. The corrected compute decks use .ic to establish the stated stored operands, check preservation and sample the output. The separate cycle actually writes the cell. The complete study was rerun. The earlier failure log and a representative initial-condition example are in debug/. They are excluded from final statistics.

**Nominal numerical check.** The largest absolute relative drift over the four cells was 0.020% for mean standby, 0.00062% for read SNM, 0.274% for worst write delay and under 0.11% for each reported mean AND/OR energy. Combined refinement tests numerical sensitivity, not fabrication or model accuracy. Do not interpret tiny differences as a process-robust advantage.

## Offline audit

Run `make check` from the project root. It compares the case list against each manifest, checks logic outputs, verifies the presence of decks and logs, recalculates the 68 nominal traces and rebuilds the summary and gain tables in a temporary directory. Only the nominal batch has raw traces in the study archive. Other batches can be audited at the CSV level or rerun with the indicated models. The separate Xschem trace is checked by its own verifier.

The original manifests predate repository integration. The runner and summary scripts now close input files explicitly and the reducer rejects duplicate cases. Their current hashes therefore differ from the archived hashes. The offline checks verify that the recorded numerical results are preserved.
