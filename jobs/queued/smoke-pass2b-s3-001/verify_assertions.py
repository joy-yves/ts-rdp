import argparse, json, math, pathlib, sys


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--work-dir", required=True)
    ap.add_argument("--results", required=True)
    args = ap.parse_args()

    spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    mpath = pathlib.Path(args.work_dir) / "s3_smoke_metrics.json"
    if not mpath.is_file():
        sys.exit(f"MISSING METRICS FILE: {mpath}")
    m = json.loads(mpath.read_text(encoding="utf-8"))

    assert m["row_count"] == spec["expected_rows"], f"row mismatch: {m['row_count']} != {spec['expected_rows']}"
    assert m["polars_height"] == 1, f"unexpected polars height: {m['polars_height']}"
    assert math.isfinite(m["mean_spread"]) and m["mean_spread"] > 0, f"bad mean_spread: {m['mean_spread']}"
    assert math.isfinite(m["p95_spread"]) and m["p95_spread"] >= m["mean_spread"], f"bad p95_spread: {m['p95_spread']}"
    print(f"PASS2B S3 ASSERTIONS OK (rows={m['row_count']}, duckdb={m['duckdb_version']}, polars={m['polars_version']})")


if __name__ == "__main__":
    main()
