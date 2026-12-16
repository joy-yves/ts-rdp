import argparse, json, os, pathlib, sys
import duckdb, polars as pl


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    bucket = os.environ.get("QUANTSTORE_S3_BUCKET", "").strip()
    ak = os.environ.get("AWS_ACCESS_KEY_ID", "").strip()
    sk = os.environ.get("AWS_SECRET_ACCESS_KEY", "").strip()
    region = os.environ.get("AWS_REGION", os.environ.get("AWS_DEFAULT_REGION", "eu-north-1")).strip()
    if not (bucket and ak and sk):
        sys.exit("MISSING S3 ENV VARS (QUANTSTORE_S3_BUCKET / AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY)")

    sym, yr, mo = spec["symbol"], spec["year"], spec["month"]
    uri = f"s3://{bucket}/ticks/parquet/symbol={sym}/year={yr}/month={mo}/part.parquet"

    con = duckdb.connect(":memory:")
    con.execute("SET memory_limit='2GB'")
    con.execute("SET threads=2")
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute(
        f"""
        CREATE OR REPLACE SECRET runner_s3 (
            TYPE s3,
            KEY_ID '{ak.replace("'", "''")}',
            SECRET '{sk.replace("'", "''")}',
            REGION '{region.replace("'", "''")}',
            SCOPE 's3://{bucket.replace("'", "''")}/'
        )
        """
    )

    df = con.execute(
        f"""
        SELECT
            COUNT(*)::BIGINT AS row_count,
            MIN(time_utc)::VARCHAR AS min_time_utc,
            MAX(time_utc)::VARCHAR AS max_time_utc,
            AVG(spread)::DOUBLE AS mean_spread,
            QUANTILE_CONT(spread, 0.95)::DOUBLE AS p95_spread,
            AVG(bid)::DOUBLE AS mean_bid
        FROM read_parquet('{uri}')
        """
    ).pl()

    assert isinstance(df, pl.DataFrame) and df.height == 1
    row = df.to_dicts()[0]
    metrics = {
        "duckdb_version": duckdb.__version__,
        "polars_version": pl.__version__,
        "s3_uri": uri,
        "polars_height": df.height,
        **row,
    }
    (out_dir / "s3_smoke_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(
        f"PASS2B S3 STREAM OK: rows={metrics['row_count']} "
        f"mean_spread={metrics['mean_spread']:.4f} p95_spread={metrics['p95_spread']:.4f}"
    )


if __name__ == "__main__":
    main()
