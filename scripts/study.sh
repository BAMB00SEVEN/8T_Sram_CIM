#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
dest=${1:-runs/study}
core=(6T 8T 6T_P 8T_PL)
run() { python3 scripts/run.py --workers "${JOBS:-2}" --out "$dest/$1" --cells "${core[@]}" "${@:2}"; }
python3 scripts/run.py --workers "${JOBS:-2}" --out "$dest/screen" --cells 6T 8T 8T_W 8T_L 8T_WL 8T_L25 8T_P 6T_P 8T_PL --leak-only --points nom hot
run base --points nom hot low slow fast ffhot sf fs
run fine --dt 2.5 --steps 3600 --gmin 1e-17
run load10 --load 10
run load40 --load 40
python3 scripts/summary.py "$dest"/{base,fine,load10,load40}
