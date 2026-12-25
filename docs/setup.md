# WSL2 and IIC-OSIC-TOOLS

Use the Linux terminal of your WSL2 distribution with a working Docker engine. If using Docker Desktop, enable integration for that distribution. Keep the project under Linux home. Run these in WSL, skipping any clone you already have. For a private repository, use a GitHub account with access. An extracted copy at the same path also works.

```bash
docker version
mkdir -p "$HOME/eda/designs"
git clone https://github.com/BAMB00SEVEN/8T_Sram_CIM.git "$HOME/eda/designs/sky130-sram-cim"
git clone --depth 1 https://github.com/iic-jku/IIC-OSIC-TOOLS.git "$HOME/IIC-OSIC-TOOLS"
cd "$HOME/IIC-OSIC-TOOLS"
export DESIGNS="$HOME/eda/designs"
./start_shell.sh
```

In the container, use the installed PDK. Keep the variable SKY_RAW unset for this route.

```bash
cd /foss/designs/sky130-sram-cim
unset SKY_RAW
export SKY_LIB="${PDK_ROOT:-/foss/pdks}/sky130A/libs.tech/ngspice/sky130.lib.spice"
test -r "$SKY_LIB" && echo "SKY130A library found"
make doctor
make check gates
make lab6
make nominal
head -5 runs/nominal/summary.csv
```

Expect 7 Python tests, 24 gate checks and 68 nominal SPICE decks for 4 variants. Each deck gets tb.cir, ngspice.log and wave.dat. Expect different numbers with a different model release. Original results are in [evidence](../evidence/README.md). Raw traces contain time in seconds, voltages in V and current in A. Keep the leading zeros in the bits field when importing CSV.

If SKY_LIB is absent, locate it with `find "$PDK_ROOT" -name sky130.lib.spice` and export the absolute SKY130A path. If NumPy or Matplotlib is missing, use a virtual environment with `python3 -m venv --system-site-packages .venv`, `source .venv/bin/activate` and `python3 -m pip install -r requirements.txt`. If you need the GUI, use `./start_x.sh` from the same host directory with WSLg and DESIGNS set. Shell mode covers all numerical tasks.

## Run the full study

```bash
JOBS=2 make study
# For a clean repeat without overwriting evidence
make nominal OUT=runs/repeat
# Select a subset for debugging
python3 scripts/run.py --cells 6T 8T --points nom slow --out runs/debug
python3 scripts/summary.py runs/debug
```

Start with one worker on a low-memory machine. The full run produces approximately 330 MB here. It stops on a failed batch. Inspect failed rows and logs before drawing conclusions. Never average a failed case away. Each destination must be new. Logs are essential even when a simulator returns exit status zero. Use a fixed IIC image tag/digest for the report. Record the launch scripts' commit with `git rev-parse HEAD` from their checkout, and the running image ID using `docker inspect --format '{{.Image}}' CONTAINER_NAME` on the host.

## Inspect a result

Open [the 6T lab](../schematics/sram6t/README.md) to inspect or redraw the cell. Use the generated run directory printed by the bench. For a four-cell run, inspect `runs/nominal/nom/8T_PL/cim_and01/tb.cir`, `ngspice.log` and `wave.dat`. This case stores 10 and should produce a low AND output at 4.8 ns.

If the batch fails, locate the first failed row in `metrics.csv` and read its log. Check the model path, supply, actual stored polarity, end time and bitline recovery. A missing transition for a stable output can be valid. The [protocol](protocol.md) defines the sampling window. Use `make study STUDY=runs/second-study` for another full run.

The blueprint PDF preserves the original project folder name. Use the paths above for this checkout.

Official references • [IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) · [SKY130 device limits](https://skywater-pdk.readthedocs.io/en/main/rules/device-details.html) · [SkyWater model source](https://github.com/google/skywater-pdk-libs-sky130_fd_pr/tree/f62031a1be9aefe902d6d54cddd6f59b57627436) · [ngspice](https://ngspice.sourceforge.io/docs.html)
