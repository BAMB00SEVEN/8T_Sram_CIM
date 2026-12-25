"""Audit the archived study offline without launching a simulator or loading a PDK."""
import csv
import json
import math
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evidence"
sys.path.insert(0, str(ROOT / "scripts"))
import run
import summary

BATCHES = {"screen": 36, "base": 544, "fine": 68, "load10": 68, "load40": 68}


def rows(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def key(row):
    return row["point"], row["cell"], row["test"], row["bits"]


class Evidence(unittest.TestCase):
    def test_coverage_and_logic(self):
        for name, count in BATCHES.items():
            folder = DATA / name
            args = SimpleNamespace(**json.loads((folder / "manifest.json").read_text())["args"])
            expected = [job[:4] for job in run.jobs(args)]
            records = rows(folder / "metrics.csv")
            self.assertEqual(len(records), count, name)
            self.assertEqual(len(set(expected)), count, name)
            self.assertCountEqual([key(r) for r in records], expected)
            for r in records:
                self.assertEqual(r["passed"], "True", key(r))
                self.assertEqual(float(r["load_fF"]), args.load)
                if len(r["bits"]) == 2:
                    a, b = map(int, r["bits"])
                    y = a & b if r["test"].endswith("_and") else a | b
                    self.assertEqual(int(r["expected"]), y)
                    self.assertEqual(float(r["Vout_V"]) > float(r["VDD"]) / 2, bool(y))

    def test_reductions(self):
        for name in ("base", "fine", "load10", "load40"):
            with tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                shutil.copyfile(DATA / name / "metrics.csv", folder / "metrics.csv")
                summary.summarize(folder)
                for filename in ("summary.csv", "gains.csv"):
                    original = rows(DATA / name / filename)
                    rebuilt = rows(folder / filename)
                    self.assertEqual(len(original), len(rebuilt))
                    for old, new in zip(original, rebuilt):
                        self.assertEqual(old.keys(), new.keys())
                        for column, value in old.items():
                            if value != new[column]:
                                self.assertTrue(math.isclose(float(value), float(new[column]),
                                                             rel_tol=1e-9, abs_tol=1e-9),
                                                (name, filename, column, value, new[column]))

    def test_nominal_traces_and_archive(self):
        # Read members directly. Never execute a deck or unpack paths from the tar file.
        expected = set()
        traces = {}
        for batch in BATCHES:
            for row in rows(DATA / batch / "metrics.csv"):
                point, cell, test, bits = key(row)
                path = f"{batch}/{point}/{cell}/{test}{bits}/"
                expected.update([path + "tb.cir", path + "ngspice.log"])
                if batch == "base" and point == "nom":
                    traces[path + "wave.dat"] = row
        self.assertEqual(len(traces), 68)
        expected.update(traces)
        with tarfile.open(DATA / "nominal-and-logs.tar.gz", "r|gz") as archive:
            for member in archive:
                self.assertTrue(member.isfile() and member.size > 0, member.name)
                expected.remove(member.name)
                if member.name not in traces:
                    continue
                row = traces[member.name]
                with tempfile.TemporaryDirectory() as tmp:
                    path = Path(tmp) / "wave.dat"
                    with archive.extractfile(member) as src, path.open("wb") as dst:
                        shutil.copyfileobj(src, dst)
                    wave = run.wrdata(path)
                values = run.measure(wave, row["cell"], row["test"], row["bits"], float(row["VDD"]))
                self.assertTrue(values.pop("passed"), member.name)
                for metric, value in values.items():
                    self.assertTrue(math.isclose(value, float(row[metric]), rel_tol=1e-8, abs_tol=1e-8),
                                    (member.name, metric, value, row[metric]))
        self.assertFalse(expected, sorted(expected)[:3])
