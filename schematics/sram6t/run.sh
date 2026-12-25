#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SKY_LIB="${SKY_LIB:-${PDK_ROOT:-/foss/pdks}/sky130A/libs.tech/ngspice/sky130.lib.spice}"
[[ -r "$SKY_LIB" ]] || { echo "Missing $SKY_LIB. Select sky130A and export SKY_LIB."; exit 1; }
for cmd in xschem ngspice python3; do command -v "$cmd" >/dev/null || { echo "Missing $cmd"; exit 1; }; done
out=$(mktemp -d "$PWD/run-XXXXXX")
echo "Outputs in $out"
rc=()
if [[ -n "${XS_RC:-}" ]]; then rc=(--rcfile "$XS_RC")
elif [[ -r "$(dirname "$SKY_LIB")/../xschem/xschemrc" ]]; then rc=(--rcfile "$(dirname "$SKY_LIB")/../xschem/xschemrc"); fi
xschem "${rc[@]}" --tcl 'append XSCHEM_LIBRARY_PATH :[pwd]' -n -s -x -q -r -o "$out" -N tb6.spice tb6.sch 2>&1 | tee "$out/netlist.log"
cd "$out"
test -s tb6.spice
grep -iE '^\.lib|^XM|^\.subckt' tb6.spice
ngspice -b tb6.spice > ngspice.log 2>&1 || { tail -35 ngspice.log; exit 1; }
if grep -iE 'error:|timestep too small|aborted|failed!' ngspice.log; then echo "See $out/ngspice.log"; exit 1; fi
grep -Ei '^(tw[01]|disturb[01]) ' ngspice.log
python3 ../verify.py wave.dat | tee check.txt
if python3 -c 'import matplotlib' 2>/dev/null; then python3 ../plot.py wave.dat; fi
echo "Results saved in $out"
