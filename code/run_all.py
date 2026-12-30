#!/usr/bin/env python3
"""Run all verification scripts for asymmetric-plaplacian-indefinite-airy-supremum."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    for script in ("verify_plap_airy_supremum.py", "verify_boundary_scan.py"):
        print(f"Running {script}...", flush=True)
        subprocess.run([sys.executable, "-IB", str(HERE / script)], check=True)
    print("ALL PASS")


if __name__ == "__main__":
    main()
