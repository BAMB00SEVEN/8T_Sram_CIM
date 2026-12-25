.PHONY: doctor gates test nominal study figures
CELLS = 6T 8T 6T_P 8T_PL
OUT ?= runs/nominal
STUDY ?= runs/study
doctor:
	@command -v ngspice
	@ngspice -v | head -3
	@python3 -c "import sys,numpy,matplotlib;sys.path.insert(0,'scripts');import bench;print(bench.models('tt'))"
	@command -v iverilog && command -v vvp
test:
	python3 -m unittest discover -s tests -v
gates:
	mkdir -p runs
	iverilog -g2012 -o runs/gates rtl/gates.v tests/gates_tb.v
	vvp runs/gates
nominal:
	python3 scripts/run.py --cells $(CELLS) --out $(OUT)
	python3 scripts/summary.py $(OUT)
	python3 scripts/plot.py $(OUT)
study:
	bash scripts/study.sh $(STUDY)
	python3 scripts/plot.py $(STUDY)/base
figures:
	python3 scripts/plot.py $(OUT)

.PHONY: check lab6
check: test
	python3 schematics/sram6t/verify.py schematics/sram6t/reference/wave.dat
lab6:
	bash schematics/sram6t/run.sh
