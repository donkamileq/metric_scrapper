"""
Lab 1.1 (psutil version): CPU usage sampling

This script replicates the manual /proc/stat approach using the psutil API.
It collects CPU utilization (total and per-core), CPU times percentages
(user/system/idle/iowait/etc.), and optionally saves the results to CSV/JSON.

Usage examples:
  python lab1_1_psutil.py --interval 1 --samples 5
  python lab1_1_psutil.py --interval 0.5 --samples 20 --percpu
  python lab1_1_psutil.py --interval 1 --samples 10 --csv cpu.csv --json cpu.json
"""

import argparse
import json
import sys
import time
import psutil
import pandas as pd
from typing import List, Dict, Any


def collect_sample(interval: float, percpu: bool) -> Dict[str, Any]:
    """
    Collect a single sample using psutil.
    - cpu_percent: overall total usage percentage over the interval
    - cpu_percent_percpu: list of per-core usage percentages (if requested)
    - cpu_times_percent: breakdown (user, system, idle, iowait, etc.) over the interval
    """
    # psutil computes over 'interval' if provided here:
    total_percent = psutil.cpu_percent(interval=interval, percpu=False)

    # For times_percent we need a 0 interval here because we've already slept above.
    times_pct = psutil.cpu_times_percent(interval=0, percpu=False)._asdict()

    sample: Dict[str, Any] = {
        "timestamp": time.time(),
        "cpu_percent_total": total_percent,
        **{f"cpu_times_pct_{k}": float(v) for k, v in times_pct.items()},
        "cpu_count_logical": psutil.cpu_count(logical=True),
        "cpu_count_physical": psutil.cpu_count(logical=False),
    }

    if percpu:
        per_core = psutil.cpu_percent(interval=0, percpu=True)  # instantaneous since we just waited
        sample["cpu_percent_percpu"] = [float(x) for x in per_core]

        # Per-core times percent (lightweight; 0 interval)
        per_core_times = psutil.cpu_times_percent(interval=0, percpu=True)
        # Keep only a couple of most useful fields to keep the output compact:
        sample["cpu_times_pct_percpu"] = [
            {"user": float(t.user), "system": float(t.system), "idle": float(t.idle)}
            for t in per_core_times
        ]

    return sample


def main():
    parser = argparse.ArgumentParser(description="Lab 1.1 psutil-based CPU sampler")
    parser.add_argument("--interval", type=float, default=1.0,
                        help="Sampling interval in seconds (default: 1.0)")
    parser.add_argument("--samples", type=int, default=10,
                        help="Number of samples to collect (default: 10)")
    parser.add_argument("--percpu", action="store_true",
                        help="Collect per-core percentages as well")
    parser.add_argument("--csv", type=str, default=None,
                        help="Path to save CSV (requires pandas)")
    parser.add_argument("--json", type=str, default=None,
                        help="Path to save JSON")
    args = parser.parse_args()

    rows: List[Dict[str, Any]] = []
    print(f"# Collecting {args.samples} samples, interval={args.interval}s, percpu={args.percpu}")
    for i in range(args.samples):
        sample = collect_sample(interval=args.interval, percpu=args.percpu)
        rows.append(sample)

        # Human-readable summary
        total = sample["cpu_percent_total"]
        u = sample.get("cpu_times_pct_user", 0.0)
        s = sample.get("cpu_times_pct_system", 0.0)
        io = sample.get("cpu_times_pct_iowait", 0.0)
        idle = sample.get("cpu_times_pct_idle", 0.0)

        print(f"[{i+1:02d}] total={total:5.1f}% | user={u:5.1f}% system={s:5.1f}% "
              f"iowait={io:5.1f}% idle={idle:5.1f}%")

        if args.percpu:
            per = sample.get("cpu_percent_percpu", [])
            # Print short per-core summary (first 8 cores or fewer)
            preview = ", ".join(f"{p:4.1f}%" for p in per[:8])
            more = f" (+{len(per)-8} cores)" if len(per) > 8 else ""
            print(f"     per-cpu: {preview}{more}")

    # Optional: save JSON
    if args.json:
        try:
            with open(args.json, "w") as f:
                json.dump(rows, f, indent=2)
            print(f"# Saved JSON to {args.json}")
        except Exception as e:
            print(f"Failed to save JSON: {e}", file=sys.stderr)

    # Optional: save CSV (requires pandas)
    if args.csv:
        if pd is None:
            print("Pandas not installed; cannot save CSV. Install with: pip install pandas", file=sys.stderr)
        else:
            # Flatten lists for CSV (store per-core fields as JSON strings)
            flat_rows = []
            for r in rows:
                r_flat = dict(r)
                if "cpu_percent_percpu" in r_flat:
                    r_flat["cpu_percent_percpu"] = json.dumps(r_flat["cpu_percent_percpu"])
                if "cpu_times_pct_percpu" in r_flat:
                    r_flat["cpu_times_pct_percpu"] = json.dumps(r_flat["cpu_times_pct_percpu"])
                flat_rows.append(r_flat)
            try:
                df = pd.DataFrame(flat_rows)
                df.to_csv(args.csv, index=False)
                print(f"# Saved CSV to {args.csv}")
            except Exception as e:
                print(f"Failed to save CSV: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
