"""Secondary analysis of two already paired policies. Never retunes or simulates."""
import argparse
import csv
import gzip
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from voice_control.experiments import digest, read, verify


def p95(values):
    return sorted(values)[math.ceil(.95 * len(values)) - 1]


def run(manifest):
    meta = read(manifest)
    path = verify(manifest) / "sessions.csv.gz"
    pairs = defaultdict(dict)
    with gzip.open(path, "rt", newline="") as stream:
        for row in csv.DictReader(stream):
            method = row["method"]
            if method not in {"F", "F-blind"}:
                continue
            key = (row["profile"], int(row["seed"]))
            if method in pairs[key]:
                raise ValueError(f"Duplicate {method} row for {key}")
            pairs[key][method] = row
    if len(pairs) != meta["config"]["sessions"]:
        raise ValueError("Missing world")
    overlap = [[], []]
    false_stops = [0, 0]
    n0 = changed = 0
    for key, pair in pairs.items():
        if set(pair) != {"F", "F-blind"}:
            raise ValueError(f"Unpaired world {key}")
        adaptive, blind = pair["F"], pair["F-blind"]
        if adaptive["h1"] != blind["h1"]:
            raise ValueError(f"Inconsistent intent in {key}")
        changed += adaptive["decision"] != blind["decision"]
        if adaptive["h1"] == "1":
            overlap[0].append(int(adaptive["overlap_ms"]))
            overlap[1].append(int(blind["overlap_ms"]))
        else:
            n0 += 1
            false_stops[0] += int(adaptive["false_stop"])
            false_stops[1] += int(blind["false_stop"])
    if not n0 or not overlap[0]:
        raise ValueError("Both intent populations are required")
    return {
        "classification": "secondary descriptive analysis",
        "run": meta["run"], "source_sha256": digest(path),
        "contrast": "F minus F-blind; identical evidence and action site",
        "worlds": len(pairs), "noninterruptions": n0, "interruptions": len(overlap[0]),
        "different_decision_times_or_stop_status": changed,
        "p95_overlap_delta_ms": p95(overlap[0]) - p95(overlap[1]),
        "false_stop_risk_delta": (false_stops[0] - false_stops[1]) / n0,
        "unavailable": "A pre-onset sensitivity check requires true onset joined from the frozen world or ground-truth trace.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    print(json.dumps(run(parser.parse_args().manifest), indent=2))
