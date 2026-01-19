#!/usr/bin/env python3
"""
Read `Industrial/equipment_anomaly_data.csv`, add dummy `date` and `machine_id` columns,
and write `Industrial/equipment_anomaly_enriched.csv`.

Usage:
	python Industrial/add_data.py

Requires: pandas, numpy
"""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np


def add_dummy_columns(input_path, output_path, start_date="2020-01-01", machine_count=10, seed=42):
	df = pd.read_csv(input_path)
	n = len(df)

	# Create a sequential date column (one day per row) starting at start_date
	start = pd.to_datetime(start_date)
	df["date"] = pd.date_range(start=start, periods=n, freq="D").strftime("%Y-%m-%d")

	# Create a pool of machine ids and assign randomly (deterministic via seed)
	rng = np.random.default_rng(seed)
	machine_ids = [f"MC-{i:03d}" for i in range(1, machine_count + 1)]
	df["machine_id"] = rng.choice(machine_ids, size=n)

	# Ensure output directory exists
	outp = Path(output_path)
	outp.parent.mkdir(parents=True, exist_ok=True)
	df.to_csv(outp, index=False)
	return df


def main():
	p = argparse.ArgumentParser(description="Add dummy date and machine_id columns to dataset.")
	p.add_argument("--input", "-i", default="Industrial/equipment_anomaly_data.csv")
	p.add_argument("--output", "-o", default="Industrial/equipment_anomaly_enriched.csv")
	p.add_argument("--start-date", default="2020-01-01")
	p.add_argument("--machines", type=int, default=10)
	p.add_argument("--seed", type=int, default=42)
	args = p.parse_args()

	df = add_dummy_columns(args.input, args.output, args.start_date, args.machines, args.seed)
	print(f"Wrote {len(df)} rows to {args.output}")


if __name__ == "__main__":
	main()

