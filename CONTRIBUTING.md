# Working on the capstone

Choose a small change, such as an 8T capture, a new load point or a layout check. Use a branch and open a pull request with the experiment and its evidence.

## Before simulation

- Run `make check` and, where Icarus is available, `make gates`.
- For an Xschem change, compare D/G/S/B order, widths, lengths and body ties to the [pin map](schematics/README.md). Run `make lab6` for the baseline.
- Record the Git revision, IIC image, tool versions and PDK revision. Keep `SKY_RAW` unset when working with the installed SKY130A library.

## Reporting a result

1. Set a new output path, for example `make nominal OUT=runs/port-length`. Preserve the original evidence.
2. Include the control, operating point, load, units, sampling window, pass count and failed cases. Label the source as schematic or extracted.
3. Attach a compact CSV, manifest and representative waveform for reviewed results. Remove machine-specific secrets and keep the PDK, raw work folders and credentials outside Git.
4. Link each numerical conclusion to a row. Separate the effect of pull-up length from read-port topology. For AND, state how complemented data was obtained.

For failed runs, keep the failing deck and first relevant error. Compare the same case before and after the fix. Update the [protocol](docs/protocol.md) and add a regression test when changing extraction rules.
